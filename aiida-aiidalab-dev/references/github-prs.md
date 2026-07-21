# GitHub and PR Workflow

## Branches

- Check current branch, upstream, and dirty status before editing.
- Create focused branches from the intended base.
- Use meaningful branch names that describe the work and follow common prefixes such as `fix/`, `bug/`, `feature/`, `docs/`, or `ci/`.
- Do not use tool-centered branch names such as `codex/...` or `agent/...`.
- Do not mix unrelated fixes just because they were discovered in the same debugging session.

## Commits

- Write human-meaningful commit messages that describe the change, for example `Fix STM vacuum-slice diagnostic`, `Add skewed-cell viewer support`, or `Document branch naming conventions`.
- Do not mention Codex in commit messages unless the commit is specifically changing Codex-related documentation or tooling.
- Prefer conventional, reviewable wording over generated-looking messages.

## PRs

- Before opening or declaring a PR ready, perform the affected-repository audit in `repository-ecosystem.md` and create, update, or identify all required companion PRs.
- Open draft PRs for experimental scientific work until real tests are complete.
- Write PR descriptions with: motivation, implementation summary, compatibility notes, tests run, and remaining risks.
- Mention Codex in the PR description when Codex helped prepare the branch, so reviewers know how the change was produced.
- Avoid citing local AiiDA PKs as durable evidence. Prefer commands, versions, paths, and reproducible observations.
- Request reviewers explicitly when the user names them.

## Review Comments and CI

- Inspect failing CI logs before guessing.
- For review comments, separate actionable fixes from design discussion.
- Push follow-up commits rather than force-pushing unless the user asks for history cleanup.
- After every push or automated bot change, inspect the authoritative GitHub PR file list and full diff against the current base. Local status and the latest commit alone cannot reveal unrelated files already present in the PR or changes added by automation.

## Bug and Feature Intake

When the AI user reports a bug or proposes a feature:

1. Analyze the current state before editing: relevant repos, branches, dirty files, installed versions, logs, and failing commands.
2. State a concise proposed action path, including whether the change is scientific, UI, workflow, dependency, or infrastructure work.
3. Identify the repository or repositories that should own the change.
4. Create focused branches only after the likely ownership and scope are clear.
5. Implement the smallest coherent change, validate it, then prepare a draft PR when it should be reviewed or shared.

Do not jump directly from a bug report to a patch in scientific or cross-repository code unless the failure mode is already clear and low risk.
