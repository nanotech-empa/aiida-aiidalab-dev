# GitHub and PR Workflow

## Strict Upstream-Freshness Gate

Before proposing a fix or creating a branch:

1. Inspect the local branch, dirty files, remotes, and installed package version without discarding local work.
2. Identify the authoritative remote and default branch, then fetch that branch and all tags. Never treat a stale local `main` or `master` as current upstream.
3. Keep the reproduction target explicit: the installed version may demonstrate the bug, but it is not automatically the correct PR base.
4. Inspect the latest published release, the current remote-default implementation, and relevant recent history.
5. Search open and recently closed PRs and issues for the same symptom, code path, or intended fix.
6. Determine whether the fix is absent, present but unreleased, or released. If it already exists, do not duplicate it; identify the first fixed release and test downstream compatibility before changing requirements.
7. Only after these checks, create a focused branch from the latest intended remote base.

Inspect `remote.<name>.fetch`: a single-branch clone can fetch `main`/`master`
successfully while leaving PR tracking refs stale. Explicitly fetch every
stacked head/base needed for a merge. Immediately after a push, compare GitHub's
reported head with the pushed commit; retry a stale response before interpreting
mergeability. Do not change a PR based on cached pre-push state.

## Match Validation to the Requested Scope

Classify the task before running validation and do not silently promote it to a
larger scope:

- **Branch or manual-test setup, no code changes:** fetch and switch to the
  exact requested revisions, preserve prior branches and dirty work, refresh
  editable metadata only when necessary, confirm import paths, and run only
  feature-relevant runtime tests. Check the PR's existing CI status and use a
  green formatting/lint check as evidence instead of repeating it locally.
- **Implementation work:** run tests and static checks that exercise the files
  or behavior changed in the current task. Install declared missing tools when
  those checks are required.
- **PR or release readiness:** run the repository's complete required test,
  pre-commit, build, documentation, and packaging checks in addition to the
  affected-repository audit.

Do not run repository-wide pre-commit, formatting, lint, build, documentation,
or release tooling merely because a branch was prepared for someone else's
manual test. Before invoking a broad tool, inspect its configuration for
language environments or native toolchains it will bootstrap and confirm that
the result is needed for the user's request. If an unexpected compiler or
unrelated package build starts, stop at the first indication and report it;
do not spend time repairing that toolchain unless the requested validation
actually depends on it.

## Credential-helper failures

If Git fails through a host credential helper (for example an Xcode-license
error) but `gh auth status` confirms valid HTTPS GitHub authentication, use
a command-scoped helper for the already authorized fetch/push:

```bash
git -c credential.helper= -c 'credential.helper=!gh auth git-credential' fetch origin
```

This does not change global Git configuration or require printing tokens.
Report the helper failure promptly; do not describe it as a stalled Git command.
Push still requires the user's publication authorization.

## Branches

- Check current branch, upstream, and dirty status before editing.
- Create focused branches from the intended base.
- Use meaningful branch names that describe the work and follow common prefixes such as `fix/`, `bug/`, `feature/`, `docs/`, or `ci/`.
- Do not include `codex` anywhere in a branch name, regardless of capitalization. Avoid other tool-centered branch names such as `agent/...`.
- Do not mix unrelated fixes just because they were discovered in the same debugging session.

## Merging PRs

Use **Squash and merge** for PRs merged for this user unless they explicitly
request another method. This also applies to native stacked PRs.

- Set `merge_method: "squash"` explicitly in GitHub tools/API requests rather
  than relying on defaults. If the current tool or repository cannot squash,
  report the constraint before merging; do not silently use merge or rebase.
- Retain legitimate `Co-authored-by` credits in the squash commit. Keep Codex
  acknowledgement in the accompanying PR text, following the commit guidance.
- A squash commit has a different identity from the PR head. Verify preservation
  using the merged diff and target-branch content; ancestry alone cannot prove
  whether squashed changes were incorporated.

## Review-branch cleanup

Squashing at final PR merge and cleaning the open review branch are separate
tasks. Before requesting review, inspect the commit list and authoritative diff
against the current intended base. Consolidate fixups and repeated dependency-pin
updates into a small set of logical feature commits; use one focused commit when
the maintainer requests it. Batch parent refreshes instead of pushing repeated
waves of merge commits through every descendant.

After a parent is squash-merged, rebase the remaining feature changes onto the
new target branch. Git ancestry alone can make already merged parent work appear
unmerged: compare the actual code and tests. Remove inherited changes from the
feature diff while preserving legitimate feature fixes and current target-branch
behavior. Do not replace current notebooks or dependency metadata with an older
feature snapshot merely to obtain a one-commit history.

For an authorized rewrite of an open PR branch:

1. Record the exact remote head and preserve it in a backup ref before rebuilding
   or rebasing. Keep the existing PR and its discussion.
2. Review the focused final diff, retain feature regressions, and verify that
   unrelated scientific inputs/algorithms and current base fixes are unchanged.
3. Publish to that same feature branch with `--force-with-lease` tied to the
   recorded head. If another writer has advanced it, stop and reconcile; never
   replace an unexpected head or use an unconditional force push.
4. Verify the remote head, commit count, changed files and PR base/body after
   publishing. Refresh only consumers of changed commit IDs; do not create another
   propagation wave merely to distribute the cleanup.

Do not rewrite `main`, `master` or immutable release tags to tidy historical
merges. A hold on merging an integration does not prevent authorized review-branch
cleanup; keep the hold explicit in the PR and do not merge it as part of cleanup.

## Post-Merge Cleanup

A merged PR proves only that committed content reached the target branch. It
does not prove that its remote branch was deleted, and it never removes local
branches, linked worktrees, or uncommitted files.

After a PR is merged or permanently closed:

1. Fetch and verify the authoritative PR state and target-branch revision.
2. Inspect the branch's linked worktree and dirty status. Compare or consolidate
   every uncommitted or unique change before deletion.
3. Remove the obsolete linked worktree, then delete the local branch.
4. Delete the remote branch when repository policy permits and GitHub did not
   remove it automatically.
5. Re-run `git worktree list`, `git branch -vv`, and `git branch -r`; keep only
   active work and intentional long-lived branches.

When the repository setting `delete_branch_on_merge` is disabled, remote task
branches require explicit cleanup. Even when it is enabled, local cleanup
remains mandatory. Do not accumulate one permanent worktree per completed
memory or documentation update.

## Integration branches

Before editing an alpha or preview stack, write down its topology from current
remote state:

1. The alpha assembly branch in each affected repository.
2. Every canonical component PR and branch whose head supplies that assembly,
   including stacked PR bases and exact head commits.
3. Every downstream preview manifest or dependency pin that consumes those
   heads.
4. The canonical PR or branch that owns each proposed change.

Treat the open component PR heads as the maintained implementation lines.
Apply every workflow, API, dependency, viewer, or compatibility change to the
canonical PR that owns it, preserving any intentional stacked-PR bases. The
integration branch is a derived alpha assembly for testing those exact heads;
it is not an implementation merge target and must not replace or supersede the
component PRs.

After the canonical PR heads move, refresh the assembly branch and downstream
exact commit pins, then retest the combined environment. Treat published alpha
tags as immutable tested snapshots; create the next tag only after the
maintained component stack and derived assembly are ready.

Do not create a parallel integration branch, replacement component PR,
successor release-preparation line, or delivery PR targeting the integration
branch merely to collect newer commits. A metadata-only alpha release step is
separate from implementation and must be identified explicitly before it is
created. If the intended branch owner, stack order, or update path is
ambiguous, stop before editing and resolve the topology with the user.

When consolidating a stacked feature line with current default-branch and
packaging/runtime work, name the authoritative source for each behavior before
resolving conflicts. Preserve audit history in backup refs. Keep merge parents
when intentionally inspecting an integration assembly; this is not a reason to
accumulate merge commits in a feature PR. Add focused regressions for manual
conflict resolutions, and compare critical source-of-truth files directly against
their authoritative head. A green merge
with no conflicts is not evidence that the intended implementation survived.
Keep the original PRs available until the consolidated diff and live behavior
are reviewed.

### Parent updates and complete-stack evidence

A stacked PR's base branch can advance after its child was prepared. Inspect
the current parent-head ancestry and the actual test files at the child tip;
propagate missing parent fixes/tests before treating tip CI as validation of
the complete series. Do not sum overlapping test counts or assume that tests
reported on an earlier slice still run at the final head.

For release cleanup, carry current default-branch CI and formatting policy
through the maintained components instead of restoring obsolete tooling from
an old feature snapshot. Inspect failing-job timestamps and logs: a result
from before a merged CI prerequisite is stale evidence, not proof that the
feature's runtime tests fail. Rerun after the prerequisite is incorporated.

Compare the derived preview with its canonical components. If a runtime fix
or regression test exists only in the assembly, assign it to the component
that owns the behavior before release. Close a superseded umbrella PR only
after checking its residual unique changes; preserve active work from other
sessions even when it currently has no PR.

## Commits

When preserving legacy production before modernizing the default branch, tag
the exact reviewed source and explicitly document its supported runtime. A tag
does not freeze dependencies, container images or database schemas. Obtain
deployment-owner confirmation that production follows the tag and retains its
tested environment before treating it as protected from future default-branch
changes. Do not infer that creating the release changed production.
Link the selected legacy release from current README/release notes, with its
runtime stated explicitly. Keep existing tags immutable; distinguish verified
requirement metadata from a freshly tested, frozen legacy installation.

- Write human-meaningful commit messages that describe the change, for example `Fix STM vacuum-slice diagnostic`, `Add skewed-cell viewer support`, or `Document branch naming conventions`.
- Do not mention Codex in commit messages unless the commit is specifically changing Codex-related documentation or tooling.
- Prefer conventional, reviewable wording over generated-looking messages.

## PRs

- Before opening or declaring a PR ready, perform the affected-repository audit in `repository-ecosystem.md` and create, update, or identify all required companion PRs.
- Open draft PRs for experimental scientific work until real tests are complete.
- Write PR descriptions with: motivation, implementation summary, compatibility notes, tests run, and remaining risks.
- Acknowledge Codex assistance in the PR description when Codex helped prepare the branch, using wording such as: "Prepared with the assistance of Codex."
- Avoid citing local AiiDA PKs as durable evidence. Prefer commands, versions, paths, and reproducible observations.
- Request reviewers explicitly when the user names them.

## Review Comments and CI

- Inspect failing CI logs before guessing.
- For review comments, separate actionable fixes from design discussion.
- Push follow-up commits rather than force-pushing unless the user asks for history cleanup.
- After every push or automated bot change, inspect the authoritative GitHub PR file list and full diff against the current base. Local status and the latest commit alone cannot reveal unrelated files already present in the PR or changes added by automation.

### Request-driven triage for Carlo

When triaging GitHub activity on Carlo's behalf, start or reopen work only for
a comment that explicitly mentions `@cpignedoli` and asks him to take action,
or for a task Carlo assigns directly. Read the comment and surrounding
discussion to identify the requested action and whether it is already satisfied.
A quoted mention, thanks, acknowledgement, review-request badge or notification,
rebase, push, force-push, or changed head alone is not a new task. Do not launch
another review, calculation, test run, or public reply solely because of one of
those events.

This criterion determines whether there is a task; it does not replace source
freshness checks for an authorized task. Once work is requested, inspect the
current head and reuse applicable evidence before deciding which checks need
to be repeated.

An organization-wide open-PR count is not the unfinished app queue. Separate
explicitly included campaign fixes, held upstream reviews, deferred scientific
work, release drafts, automated maintenance and older proposals outside the
agreed scope. Keep exact heads/bases and reasons. An old PR is not automatically
superseded; closing it needs content/incorporation or an explicit retirement
decision. Respect an explicitly local-only cleanup request.

Existing reviewer requests do not need to be repeated. When the user explicitly
asks for a reminder, inspect recent comments first and send one focused reminder
covering the relevant PRs. Verify the published comment and retain review holds;
the reminder itself does not authorize merge, installation or external release.

### Practical importance of review findings

Start with normal and reasonably foreseeable user workflows. For a proposed
fix, explain who could encounter the failure, how the application could reach
that state, and its practical consequence. Distinguish a production path from
a state created only by a test, such as deliberately replacing setup resources
with unrelated nodes. Lack of a reported incident alone does not establish
that a scenario is unrealistic; state uncertainty when the path is unclear.

When only an artificial reproduction is known, label it explicitly, for example:

> This issue was reproduced in a deliberately constructed scenario. We have
> no evidence of it occurring in normal use, so I would consider it an optional,
> non-blocking improvement with low priority.

Confirm whether the requested fixes work separately from any newly discovered
edge cases. Do not repeatedly expand a focused retest into additional defensive
checks or delay a merge for artificial scenarios without credible user impact.
Respect a maintainer's decision to defer such improvements unless new evidence
changes the assessment. Explicitly requested robustness testing can examine
those cases, but its findings still need this context.

Weigh consequences as well as likelihood: a credible path to incorrect
scientific results, data loss, or a security failure can justify action even
when uncommon.

### Inviting external contributors

Before asking someone outside the upstream team to help with an issue or PR,
check the repository's contribution guidance, relevant maintainer comments,
issue labels and overlapping PRs. Maintainers may temporarily restrict outside
contributions during a release or reserve an issue for internal work. Follow
the stated restriction within its scope and recheck it before later invitations.
Labels such as `good-first-issue` or `help-wanted` are repository-specific
signals, not a universal prerequisite for contributing.

Say explicitly whether the request is to run a reproducer, review an existing
PR or implement a fix. Review/testing requests do not assign the issue or grant
permission to submit a new implementation; do not assume they are exempt from
an explicit restriction on outside involvement. An invitation from a PR author
is not maintainer authorization. When an open PR already addresses the report,
link it and identify any remaining work before encouraging another PR.

The dated aiida-core #7729 example and the maintainer's release-period guidance
are recorded in the
[upload/retrieval memory](../memory/topics/aiida-aiidalab-platform.md#calcjob-upload-and-retrieval-recovery-2026-10-09).

### Review-request permissions

GitHub's organization-repository `Triage` role is sufficient to request pull
request reviews without granting push access. Only a repository administrator
(or an organization owner, who has repository admin access) can grant or change
that role. A fork-based PR author with only public read access can mention a
reviewer in the PR body or an authorized comment, but cannot assign the reviewer
formally. When this blocks review assignment, ask a repository admin for the
least required role, normally `Triage`; do not request `Write` merely to use the
reviewer control. Verify the effective permission after it changes.

### Public-write safety

**Mandatory gate: do not publish or merge until every reference and intended
closing action has been verified.** This applies to new and edited PR/issue
bodies, comments, reviews, commit messages and generated squash messages.

1. Resolve the exact destination `owner/repository`, object number, base/head
   branches and current head commit. A number copied from another discussion
   does not establish its repository.
2. Enumerate every issue/PR reference in the final outgoing text. Verify its
   intended repository, number and title from authoritative GitHub metadata.
   Use `owner/repository#number` or a full URL for **every** cross-repository
   reference. An app name before a bare number does not change GitHub's link
   target, and an earlier qualified reference does not qualify later numbers.
   Bare `#number` is permitted only for a verified object in the destination
   repository. Use qualified references throughout multi-repository summaries,
   including table cells, follow-up sentences and link labels that could be
   mistaken for local references. If ownership is unresolved, stop the write
   and resolve it; never guess or publish first and check later.
3. Check automatic-closing syntax separately. Inspect the PR body, included
   commit messages and proposed squash message for `close`, `closes`, `closed`,
   `fix`, `fixes`, `fixed`, `resolve`, `resolves`, `resolved` and punctuation
   variants followed by a reference. A full URL does **not** prevent automatic
   closure. Use a closing expression only when closing that exact verified
   target is intended and authorized by the task. For related or dependent
   work, use neutral wording such as `Companion PR:` or `Related work:`; never
   label a companion link `fix:`. Before merging, repeat this check on the
   current GitHub body/messages and inspect linked closing targets when exposed.
   Correct accidental closing expressions before proceeding.
4. Preserve the established formatting and style of files primarily authored
   by someone else. Keep compatibility edits focused; do not combine them with
   cosmetic restructuring unless the restructuring is required and explained.
5. Send multiline Markdown through a structured tool argument, body file or
   standard input. Do not pass escaped `\\n` sequences that render literally,
   or shell quoting that expands command substitutions or corrupts backticks.
6. Read the object back from GitHub after every mutation. Verify the published
   text and actual link targets, state, base/head, current head commit and PR
   diff. After merging, verify intended closure effects; if another object
   closes unexpectedly, inspect its timeline/closing source before attributing
   the action to the user. Correct malformed or stale text in the original
   object when that preserves the discussion; avoid a noisy correction comment
   unless an audit trail is needed.

Example: text posted in `nanotech-empa/aiidalab-ai-assistant` referring to the
PDOS PR must say `nanotech-empa/aiidalab-empa-surfaces#358` or use its full URL.
`Surfaces #358` would link to the wrong repository. A safe companion reference
is `Companion PR: nanotech-empa/aiidalab-empa-surfaces#358`; a closing keyword
before that otherwise correct reference can still close it unintentionally.

## Bug and Feature Intake

When the AI user reports a bug or proposes a feature:

1. Analyze the current state before editing: relevant repos, branches, dirty files, installed versions, logs, and failing commands.
2. State a concise proposed action path, including whether the change is scientific, UI, workflow, dependency, or infrastructure work.
3. Identify the repository or repositories that should own the change.
4. Create focused branches only after the likely ownership and scope are clear.
5. Implement the smallest coherent change, validate it, then prepare a draft PR when it should be reviewed or shared.

Do not jump directly from a bug report to a patch in scientific or cross-repository code unless the failure mode is already clear and low risk.

## Licensing, software attribution and scientific credit

Follow the [public credit guide](https://github.com/nanotech-empa/.github/blob/main/CITATION_GUIDANCE.md) when copying code, preparing software
citation metadata, documenting scientific workflows or describing contributions.

Preserve existing authorship, copyright, licence notices, contributor credits
and funding acknowledgements, especially for independent and upstream projects.
AiiDA/AiiDAlab dependency acknowledgements do not transfer ownership, replace
those declarations or imply endorsement. A single PR author is not necessarily
the author of the whole implementation.

Keep three distinct records:

- **Licence compliance:** retain the notices required by the applicable licence,
  including separate notices for vendored components. A name or link is not a
  substitute. Do not insert paper-citation clauses into an MIT licence.
- **Software attribution:** identify the original repository, relevant credited
  contributors, and exact release or commit. Use verified software DOI metadata;
  a DOI for an older release must not identify newer unreleased code.
- **Scientific credit:** acknowledge AiiDA and cite its three official papers when
  it helped the research; acknowledge AiiDAlab and cite both platform papers when
  it was used. Add the Wang QE-app paper for actual use of that app or relevant
  derived work. Quantum ESPRESSO or aiida-quantumespresso use alone does not imply
  QE-app use. Retain citations to other software, codes and methods actually used.

For CITATION.cff, use existing maintainer-declared or published software creator
metadata. Account for its effect on future GitHub/Zenodo citation exports; do
not silently replace an established named author list with a project or platform
team. Keep upstream scientific references separate from the software citation,
and do not make an AiiDA paper the preferred citation merely because the package
uses AiiDA. Flag ambiguous authorship or missing licence metadata instead of
inventing it. Synchronising an installed skill is a separate action from editing
this version-controlled guidance.
