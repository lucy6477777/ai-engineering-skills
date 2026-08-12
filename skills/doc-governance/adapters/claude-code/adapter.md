# Claude Code Adapter

This adapter implements the tool-agnostic `doc-governance` protocol with Claude Code project skills, subagents, hooks, and project instructions.

## Contents

- `agents/`: read-only reviewer roles that implement `references/reviewer-protocol.md`.
- `hooks/document-change-reminder.sh`: adds cascade context after Claude edits the requirements document.
- `hooks/session-governance-status.sh`: reports missing governance docs or a pending kickoff review without injecting entire documents.
- `settings-hooks-snippet.json`: project hook configuration.
- `claude-instructions-snippet.md`: concise rules for the target project's `CLAUDE.md`.
- `scripts/install.sh`: dry-run-first installer with backups and idempotent settings merge.

## Install

From the target project root, preview first:

```bash
bash /path/to/ai-engineering-skills/skills/doc-governance/adapters/claude-code/scripts/install.sh
```

Apply only after reviewing the target list:

```bash
bash /path/to/ai-engineering-skills/skills/doc-governance/adapters/claude-code/scripts/install.sh --apply
```

Use `--project /absolute/path` to target another project.

The installer copies the portable skill to `.claude/skills/doc-governance`, installs reviewer agents and hooks, merges hook configuration into `.claude/settings.json`, appends one managed instruction block to `.claude/CLAUDE.md`, and backs up existing managed targets under `.claude/doc-governance-backups/`.

## Design boundaries

- Hooks are reminders and state signals, not the governance source of truth.
- `PostToolUse` runs after an edit; the reminder cannot undo the edit.
- IDE edits, shell scripts, merges, and other agents may bypass the edit hook. Session review and stable change IDs remain necessary.
- Static policy belongs in `CLAUDE.md`; the session hook emits only dynamic status to avoid repeated full-document injection.
- Reviewer prompts omit a fixed model so they inherit the active conversation model.
- The adapter does not depend on `/workflow`, `/loop`, or experimental agent hooks.

The included settings and subagent frontmatter follow the current Claude Code hook and custom-subagent formats. Recheck official Claude Code documentation when upgrading the adapter because tool configuration can evolve.
