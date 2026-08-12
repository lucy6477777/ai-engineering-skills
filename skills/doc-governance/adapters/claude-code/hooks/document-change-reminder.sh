#!/usr/bin/env bash
set -uo pipefail

INPUT="$(cat)"
FILE_PATH="$(printf '%s' "$INPUT" | python3 -c '
import json, sys
try:
    payload = json.load(sys.stdin)
    print(payload.get("tool_input", {}).get("file_path", ""))
except Exception:
    print("")
' 2>/dev/null)"

REQUIREMENT_PATH="${DOC_GOVERNANCE_REQUIREMENT_PATH:-.claude/docs/PRD.md}"

case "$FILE_PATH" in
  "$REQUIREMENT_PATH"|*/"$REQUIREMENT_PATH")
    python3 - <<'PY'
import json

message = """The requirements document changed. Treat this as a governance reminder, not proof that the cascade is complete. Before implementation: identify or assign the CR-* ID; classify the change; assess plan, architecture, data-spec, ADR, validation, and handoff impact; present committed-scope changes for confirmation; run consistency review; and run kickoff review when existing tasks or contracts are affected. PostToolUse cannot undo this edit, and edits made through Bash, an IDE, merges, or other agents may bypass this hook."""

print(json.dumps({
    "hookSpecificOutput": {
        "hookEventName": "PostToolUse",
        "additionalContext": message,
    }
}))
PY
    ;;
esac

exit 0
