#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ADAPTER_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
SKILL_ROOT="$(cd "$ADAPTER_DIR/../.." && pwd)"
PROJECT_ROOT="$(pwd -P)"
APPLY=0

usage() {
  printf 'Usage: %s [--apply] [--project /absolute/path]\n' "$0"
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --apply)
      APPLY=1
      shift
      ;;
    --project)
      if [ "$#" -lt 2 ]; then
        usage >&2
        exit 2
      fi
      PROJECT_ROOT="$(cd "$2" && pwd -P)"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      printf 'Unknown argument: %s\n' "$1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

SETTINGS="$PROJECT_ROOT/.claude/settings.json"
if [ -f "$SETTINGS" ]; then
  python3 - "$SETTINGS" <<'PY'
import json, sys
with open(sys.argv[1], encoding="utf-8") as handle:
    json.load(handle)
PY
fi

printf 'Project: %s\n' "$PROJECT_ROOT"
printf 'Mode: %s\n' "$([ "$APPLY" -eq 1 ] && printf apply || printf dry-run)"
printf 'Targets:\n'
printf '  .claude/skills/doc-governance/{SKILL.md,references/,adapters/}\n'
printf '  .claude/agents/{plan-reviewer,doc-consistency-reviewer,implementation-kickoff-reviewer,architecture-decision-reviewer}.md\n'
printf '  .claude/hooks/{doc-governance-session-status,doc-governance-document-change}.sh\n'
printf '  .claude/settings.json\n'
printf '  .claude/CLAUDE.md\n'

if [ "$APPLY" -ne 1 ]; then
  printf 'Dry run only. Re-run with --apply after reviewing these targets.\n'
  exit 0
fi

STAMP="$(date +%Y%m%d-%H%M%S)-$$"
BACKUP_DIR="$PROJECT_ROOT/.claude/doc-governance-backups/$STAMP"
TARGET_SKILL="$PROJECT_ROOT/.claude/skills/doc-governance"

mkdir -p "$BACKUP_DIR" "$TARGET_SKILL/references" "$TARGET_SKILL/adapters" "$PROJECT_ROOT/.claude/agents" "$PROJECT_ROOT/.claude/hooks"

backup_path() {
  local source_path="$1"
  local relative_path="$2"
  if [ -e "$source_path" ]; then
    mkdir -p "$(dirname "$BACKUP_DIR/$relative_path")"
    cp -R "$source_path" "$BACKUP_DIR/$relative_path"
  fi
}

backup_path "$TARGET_SKILL" "skill"
backup_path "$PROJECT_ROOT/.claude/agents/plan-reviewer.md" "agents/plan-reviewer.md"
backup_path "$PROJECT_ROOT/.claude/agents/doc-consistency-reviewer.md" "agents/doc-consistency-reviewer.md"
backup_path "$PROJECT_ROOT/.claude/agents/implementation-kickoff-reviewer.md" "agents/implementation-kickoff-reviewer.md"
backup_path "$PROJECT_ROOT/.claude/agents/architecture-decision-reviewer.md" "agents/architecture-decision-reviewer.md"
backup_path "$PROJECT_ROOT/.claude/hooks/doc-governance-session-status.sh" "hooks/doc-governance-session-status.sh"
backup_path "$PROJECT_ROOT/.claude/hooks/doc-governance-document-change.sh" "hooks/doc-governance-document-change.sh"
backup_path "$SETTINGS" "settings.json"
backup_path "$PROJECT_ROOT/.claude/CLAUDE.md" "CLAUDE.md"

cp "$SKILL_ROOT/SKILL.md" "$TARGET_SKILL/SKILL.md"
cp -R "$SKILL_ROOT/references/." "$TARGET_SKILL/references/"
cp -R "$SKILL_ROOT/adapters/." "$TARGET_SKILL/adapters/"
cp "$ADAPTER_DIR/agents/"*.md "$PROJECT_ROOT/.claude/agents/"
cp "$ADAPTER_DIR/hooks/session-governance-status.sh" "$PROJECT_ROOT/.claude/hooks/doc-governance-session-status.sh"
cp "$ADAPTER_DIR/hooks/document-change-reminder.sh" "$PROJECT_ROOT/.claude/hooks/doc-governance-document-change.sh"
chmod +x "$PROJECT_ROOT/.claude/hooks/doc-governance-session-status.sh" "$PROJECT_ROOT/.claude/hooks/doc-governance-document-change.sh"

python3 - "$SETTINGS" "$ADAPTER_DIR/settings-hooks-snippet.json" <<'PY'
import json, os, sys

target, snippet_path = sys.argv[1], sys.argv[2]
data = {}
if os.path.exists(target):
    with open(target, encoding="utf-8") as handle:
        data = json.load(handle)
with open(snippet_path, encoding="utf-8") as handle:
    snippet = json.load(handle)

hooks = data.setdefault("hooks", {})
for event, incoming_entries in snippet.get("hooks", {}).items():
    existing_entries = hooks.setdefault(event, [])
    existing_commands = {
        hook.get("command")
        for entry in existing_entries
        for hook in entry.get("hooks", [])
        if isinstance(hook, dict)
    }
    for entry in incoming_entries:
        commands = {
            hook.get("command")
            for hook in entry.get("hooks", [])
            if isinstance(hook, dict)
        }
        if not commands.intersection(existing_commands):
            existing_entries.append(entry)
            existing_commands.update(commands)

os.makedirs(os.path.dirname(target), exist_ok=True)
with open(target, "w", encoding="utf-8") as handle:
    json.dump(data, handle, ensure_ascii=False, indent=2)
    handle.write("\n")
PY

CLAUDE_FILE="$PROJECT_ROOT/.claude/CLAUDE.md"
MARKER="BEGIN doc-governance managed block"
if [ -f "$CLAUDE_FILE" ] && grep -q "$MARKER" "$CLAUDE_FILE"; then
  printf 'Instruction block already present; left unchanged.\n'
else
  mkdir -p "$(dirname "$CLAUDE_FILE")"
  touch "$CLAUDE_FILE"
  printf '\n' >> "$CLAUDE_FILE"
  cat "$ADAPTER_DIR/claude-instructions-snippet.md" >> "$CLAUDE_FILE"
fi

printf 'Installed doc-governance adapter. Existing managed targets were backed up under %s\n' "$BACKUP_DIR"
