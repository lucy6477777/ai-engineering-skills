# AI Engineering Skills

Personal engineering skills for AI-assisted software work.

This repository keeps reusable Codex skills for long-running engineering collaboration:

- `engineering-collaboration`: general work protocol for requirements, design, implementation, diagnosis, validation, Git/PR work, and handoff.
- `architecture-docs`: create and maintain AI-readable project architecture documentation.
- `doc-governance`: keep requirement, plan, architecture, and data-contract documents consistent as a project changes.
- `game-motion-visual-qa`: record and independently verify runtime game motion, visual quality, reference fidelity, and game feel with evidence-based gates.

The repository is intentionally structured as multiple small skills instead of one large skill. Each skill should have a clear responsibility and load detailed references only when needed.

## Structure

```text
skills/
  engineering-collaboration/
    SKILL.md
    references/
  architecture-docs/
    SKILL.md
    references/
  doc-governance/
    SKILL.md
    references/
    adapters/
      claude-code/
      codex/
      generic/
  game-motion-visual-qa/
    SKILL.md
    agents/
    references/
    scripts/
notes/
  retrospectives/
```

Use `notes/` for raw retrospectives, ideas, and unfinished rules. Promote only stable, reusable instructions into `skills/`.

## Design principles

- Keep each `SKILL.md` concise.
- Put detailed procedures in `references/`.
- Keep tool-specific automation out of core rules.
- Treat Claude Code, Codex, Cursor, and generic chat tools as adapters over the same engineering protocols.
- Prefer code-grounded facts, explicit uncertainty, and verifiable workflows.

The Claude Code adapter is operational rather than conceptual: it includes read-only reviewer agents, reminder hooks, a settings snippet, project instructions, and a dry-run-first installer. The Codex and generic adapters map the same protocol to environments without Claude-specific hooks. Adapters do not duplicate the core governance rules.
