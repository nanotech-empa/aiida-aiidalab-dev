# GitHub and PR Workflow

## Branches

- Check current branch, upstream, and dirty status before editing.
- Create focused branches from the intended base.
- Do not mix unrelated fixes just because they were discovered in the same debugging session.

## PRs

- Open draft PRs for experimental scientific work until real tests are complete.
- Write PR descriptions with: motivation, implementation summary, compatibility notes, tests run, and remaining risks.
- Avoid citing local AiiDA PKs as durable evidence. Prefer commands, versions, paths, and reproducible observations.
- Request reviewers explicitly when the user names them.

## Review Comments and CI

- Inspect failing CI logs before guessing.
- For review comments, separate actionable fixes from design discussion.
- Push follow-up commits rather than force-pushing unless the user asks for history cleanup.
