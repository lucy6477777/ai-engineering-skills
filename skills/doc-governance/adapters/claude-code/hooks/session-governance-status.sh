#!/usr/bin/env bash
set -uo pipefail

PROJECT_ROOT="${CLAUDE_PROJECT_DIR:-$(pwd)}"
DOC_DIR="${DOC_GOVERNANCE_DOC_DIR:-$PROJECT_ROOT/.claude/docs}"
MISSING=()

for name in PRD.md plan.md architecture.md data-spec.md; do
  if [ ! -f "$DOC_DIR/$name" ]; then
    MISSING+=("$name")
  fi
done

if [ "${#MISSING[@]}" -gt 0 ]; then
  printf '[doc-governance] Missing governance documents in %s: %s. Initialize or map the missing document roles before implementation that depends on them.\n' "$DOC_DIR" "${MISSING[*]}"
fi

PLAN_FILE="$DOC_DIR/plan.md"
if [ -f "$PLAN_FILE" ] && grep -Eqi 'cascade complete; kickoff review pending|级联完成[，, ]+待复工评审' "$PLAN_FILE"; then
  printf '[doc-governance] The plan records a pending implementation kickoff review. Reconcile current code and partial work with the confirmed plan before editing implementation files.\n'
fi

exit 0
