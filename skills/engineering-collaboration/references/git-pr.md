# Git and PR Protocol

Use this reference for branch, commit, push, PR, and review workflows.

## Branch start

If the target directory is a Git repository and the user has authorized coding work:

```text
git checkout main
git pull origin main
git checkout -b <type>/<short-description>
```

If the repository has no initial commit or no usable `main` ref, state that and create an appropriate task branch before editing.

## Authorization boundaries

Allowed as normal task-local implementation steps:

- inspect status and diff
- create a task branch
- edit task files
- run local tests
- inspect staged scope

Require explicit authorization:

- commit
- push
- force push
- create or update PR
- write to production or external systems
- run long, costly, or destructive experiments
- delete data
- destructive Git recovery

## Commit and PR hygiene

- Stage only task-related files.
- Exclude scratch files, local notes, generated junk, and secrets.
- Run the relevant build, tests, lint, and `git diff --check` before proposing a commit.
- Use commit messages that describe intent or result.
- Keep one logical intent per commit; split documentation and implementation only when that improves review clarity.
- PR descriptions should cover background, changes, design boundaries, validation, compatibility, deployment/config needs, and known limits.
- For cross-repository changes, include merge order, deployment order, compatibility window, repository ownership, and required checks.

Describe only the current design and actual implementation in the PR. Remove superseded draft reasoning from the formal description.
