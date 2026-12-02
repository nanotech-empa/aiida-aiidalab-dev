---
name: aiida-aiidalab-dev
description: Develop, patch, test, release or deploy EMPA scientific apps and workflows for AiiDA, AiiDAlab, openBIS/pyBIS, ORCA, CP2K, Quantum ESPRESSO, BandUPpy, ITensor and Daint/ALPS. Includes maintainer procedures, scientific validation and cross-repository work. Use “update live memory” or “check live memory” for the shared development record.
---

# AiiDA/AiiDAlab Development

Use this skill as the shared operating procedure for EMPA AiiDA and AiiDAlab work. Treat it as guardrails, not as a substitute for reading the current code and checking the actual environment.

For routine app use, select the companion skills for AiiDA process/results, AiiDAlab navigation, openBIS records, transfers or quantum energy. This package retains the detailed engineering procedures and development memory.

## Core Rules

- At the end of each manual AiiDAlab GUI test, record the result and how to reopen it in the existing report or chat, then close the browser tabs belonging to the completed test. Keep tabs needed by active tests or pending user review, preserve unrelated tabs, and verify cleanup before starting the next case. Include this instruction in browser-agent handoffs for every app; see the [GUI tab lifecycle](references/aiida-aiidalab-workflow.md#manual-gui-tests-and-browser-tabs).
- Work in the real AiiDAlab environment when the user asks for instance testing. Do not create a separate virtualenv unless explicitly requested. Before requesting that exception, explain that Python-package isolation does not isolate AiiDA configuration, database, repository, broker or daemon; a newer AiiDA can silently rewrite the shared config and leave a working container unable to restart. Explain why the environment is needed and the concrete isolation/rollback plan. Approval to create it is not approval to access or migrate the live profile.
- **STRICT — Isolate AiiDA state before any alternate-environment execution.** For a venv, Conda environment, `uv run`, development checkout or other interpreter with a different AiiDA, set and verify a fresh, command-scoped `AIIDA_PATH` before imports, CLI commands, installation hooks or test collection. Use independent test storage, repository and broker/daemon state; never copy a live profile into it as a shortcut. Do not change global shell defaults. A nominally read-only `verdi` command can upgrade the config. Preserve and compare the live config around the work, and verify compatibility with the startup interpreter before calling the instance restart-safe. Read `references/aiida-aiidalab-workflow.md` for the isolation and recovery procedure.
- Treat direct, non-mutating inspection of already authorized locations as standing-authorized. Use commands such as `rg`, `cat`, `head`, `tail`, `stat`, `git status`, `git diff`, `git log`, `git show`, and narrowly scoped read-only `verdi` subcommands without asking for task-level confirmation. If the host sandbox still requires approval, request a reusable prefix for the exact read-only subcommand family; never whitelist a broader command family that also contains mutating operations. See `references/aiida-aiidalab-workflow.md`.
- Inspect the current environment before installing or changing packages: Python executable/version, AiiDA, AiiDAlab, ipywidgets, relevant package paths, and `pip check`.
- Reuse recorded installation procedures before designing another bootstrap. Read the relevant living-memory handoff and maintained setup/catalog scripts, identify what is already installed and verified, and extend only the demonstrated platform or deployment gap. Keep reusable recipes in their canonical repositories; private campaign records are evidence locators, not runtime dependencies. See [maintained native installers](references/local-development-codes.md#reuse-maintained-installers).
- **RED FLAG — Load AiiDA ORM nodes only where and when they are needed; never retain or share them.** Treat every `Node` instance as short-lived and confined to the thread and immediate operation that loaded it because its database/backend session state is not safely transferable or suitable for long-lived state. Store only a PK/UUID (prefer UUID for durable references) or plain serialized data in widget/service attributes, module globals, caches, closures, queues, callbacks, and futures. Call `load_node(identifier)` at the point of use, discard that instance after the operation, and reload in every later operation or consuming thread. Audit inputs and return values so live ORM nodes never cross a thread or lifetime boundary. See `references/aiida-aiidalab-workflow.md`.
- For a new Docker image, treat GitHub access as an explicit bootstrap step before private repositories, PRs, releases, or living-memory publication: install `gh`, have the user complete `gh auth login` with GitHub.com/HTTPS, and require a successful `gh auth status`. Never expose or record its token.
- Use the canonical Daint login hostname `daint.alps.cscs.ch`; use the short
  name `daint` only when it is known to be a configured alias. When a
  previously working CSCS/Daint SSH connection reaches CSCS but authentication
  suddenly fails, first ask the AI user to verify and renew/reset their CSCS
  authentication. A local `Could not resolve hostname daint` error instead
  means the short alias is unavailable; retry the canonical hostname. Do not
  manipulate SSH agents, add keys, or try alternate identities and connection
  paths unless the AI user explicitly asks for SSH troubleshooting. See
  `references/daint-alps.md`.
- Protect scientific meaning. Before patching FFTs, extrapolation, coordinate transforms, periodic-boundary handling, pseudopotential/input generation, provenance semantics, HPC wrappers, or anything affecting physical results, explain the diagnosis and ask the AI user whether the change makes scientific sense.
- Distinguish defensive software guards from physical validity. A guard that prevents a crash must not hide a physically invalid input; warnings should say what scientific assumption may be violated.
- For the modern EMPA application line, enforce Python >=3.12, `aiida-core` >=2.9.4, and AiiDAlab >=26.9.0. On November 18 the user explicitly chose core 2.9.4 as the owned modern CI target, retiring the older core 2.8 matrix and migration exception. This is a support-policy decision, not evidence that older core versions fail. Distinguish intended policy from actual installed/declaration alignment. Preserve immutable legacy compatibility releases and respect mature upstream projects' own support policies.
- A maintainer-approved compatibility window for a named branch or PR may temporarily override that general floor. Keep the exception narrowly scoped, test with the exact old and current interpreters, document why it exists and when it can be retired, and do not merge a separate runtime-migration branch until the compatibility window is intentionally closed.
- The earlier CP2K/backend/Surfaces/Nanoribbons/CDXML core >=2.8 migration window is historical and superseded for the owned modern line. Do not reintroduce its old requirements/CI while porting an older feature branch. See `references/repository-ecosystem.md` for scope and frozen legacy handling.
- Make the remaining compatibility targets explicit before changing requirements: AiiDAlab, ipywidgets, and the relevant plugin/app versions. Discuss changes to those targets before editing dependency pins.
- **STRICT — Evidence-gate every dependency or release-constraint change.** For a compatibility fix, record the exact failing command and environment with the existing constraint, identify and test the first version that works, and justify every upper bound with the first failing or unsupported version, an upstream API/support boundary, or a security requirement. An explicitly approved support-policy change is a separate justification: cite that decision and test its boundary, without inventing a failure on older versions. A newer version merely resolving, being installed, or appearing to work is not sufficient evidence. If neither boundary evidence nor an explicit policy decision exists, keep or restore the existing constraint. Include the justification in the commit or PR description.
- **STRICT — Execute the release/installation preflight before PR-fix development or acceptance.** Reconstruct expectations from canonical agreed components and explicit include/held/deferred/frozen/uncertain decisions. Run `scripts/release_preflight.py check` in the target interpreter, checking declarations, installed metadata, actual import origins, source content and reviewed overlays independently. Save manifest/source fingerprints in handoffs and invalidate qualification after relevant changes. Acceptance requires PASS. A failed runtime remains unqualified, while read-only diagnosis and focused remediation on verified latest canonical development source may proceed under existing authorization and freshness rules. Never turn an old whole-file runtime candidate into the PR base. See [the executable preflight](references/release-preflight.md).
- **GitHub triage for Carlo — act on explicit requests.** Start or reopen work from GitHub activity only when a comment explicitly mentions `@cpignedoli` and asks Carlo to act, or Carlo assigns the task directly. A rebase, changed head, review-request notification, or mention without an action request does not by itself authorize another review, rerun, or reply. Check whether the request is already satisfied. See [request-driven triage](references/github-prs.md#request-driven-triage-for-carlo).
- **STRICT — Pass the upstream-freshness gate before proposing or creating a PR.** Treat the installed or locally checked-out reproduction version separately from the PR development base. Fetch the remote default branch and tags, inspect the latest release and current remote code, and search open and recently closed related PRs/issues before editing. Branch only from the latest intended remote base. If upstream already contains the fix, do not open a duplicate PR; identify whether the fix is released and test the first release that contains it. See `references/github-prs.md`.
- **STRICT — Pass the alpha integration-topology gate before editing a preview stack.** First name the alpha assembly branch, every canonical component PR/branch that supplies it, and the exact downstream pins that consume it. Check whether later component heads actually contain the current parent fixes and tests; matching base-branch names and green tip CI do not establish that propagation. Implementation changes must be committed to those canonical component PRs, never proposed for merge into the alpha integration branch. Refresh the assembly branch and downstream exact pins only after the component heads move, test the integrated state, and only then cut a new alpha. Released alpha tags are immutable snapshots. Do not create a parallel integration branch, successor release branch, or delivery PR targeting the integration branch as a substitute for updating the canonical PRs. Stop before editing when the topology or branch ownership is unclear. See `references/github-prs.md`.
- **STRICT — GitHub reference validation is a blocking gate before every write and merge.** Resolve the destination repository and verify every referenced issue/PR against its actual owner and repository. Every cross-repository reference must use `owner/repository#number` or a full URL; never copy a bare `#number` from another repository, even beside an app name or after an earlier qualified reference. Bare numbers are permitted only after verifying that they belong to the destination repository; use qualified references throughout multi-repository summaries. An unresolved reference blocks publication until corrected. Audit closing keywords and their exact targets in PR bodies and commit/squash messages before publication and again before merge: never use `fix:`, `fixes`, `closes`, `resolves` or their variants merely to introduce a companion link. Automatic closure requires an intentionally authorized target; otherwise use neutral wording such as `Companion PR:`. Retrieve and verify the final GitHub text, links, state, base/head and authoritative diff after every mutation. Preserve authors' established formatting and submit multiline Markdown through a structured argument, body file or standard input. Follow [the mandatory reference and closure checks](references/github-prs.md#public-write-safety).
- **PR merges — use Squash and merge by default.** Unless the user explicitly requests another method, select `merge_method: "squash"` in GitHub tools and APIs, including native stacked PRs. Do not fall back to merge commits or rebase-and-merge because of a tool limitation; report the constraint before merging. See [the PR merge policy](references/github-prs.md#merging-prs).
- **Clean open PR history before review.** Final squash merging does not make a noisy feature branch reviewable. Consolidate fixups and repeated pin/parent updates, and rebase descendants after a parent is squash-merged; do not accumulate propagation merge waves. Keep the diff focused on the feature and preserve current default-branch fixes. For authorized history cleanup, retain the old head and publish with an explicit force-with-lease; never rewrite shared default branches or release tags. See [review-branch cleanup](references/github-prs.md#review-branch-cleanup).
- Before inviting external contributors to an upstream issue or PR, check repository guidance, issue labels and current maintainer instructions. State whether the requested help is reproducer testing, review or implementation; do not imply issue assignment or maintainer authorization. Follow repository-specific restrictions without imposing a universal label requirement. See `references/github-prs.md`.
- Never rewrite immutable scientific attributes/repositories/provenance or delete/recreate existing AiiDA nodes to retrofit metadata. Explicitly requested labels, descriptions or extras may be updated through supported APIs, narrowly and with verification; they do not authorize scientific-node migration or archive replacement. New scientific work should add new nodes with proper provenance.
- Prefer UUIDs over PKs in persistent documentation, PR descriptions, and saved config. PKs are local convenience identifiers only.
- Track repository boundaries. Workflows and calculation plugins usually live in repositories such as `aiida-nanotech-empa`, `aiida-qe`, `aiida-cp2k`, or domain packages; GUIs and property plugins usually live in AiiDAlab repositories such as `aiidalab-empa-surfaces`, `aiidalab-qe`, or `aiidalab-qe-pp`. If one side changes, check the connected side.
- A successful standalone plugin WorkChain is not an end-to-end AiiDAlab property-plugin test. When the user asks to validate submission from the app, also load the host entry point, build and submit the host parent WorkChain through the property adapter, preserve the UI metadata that the real submission path writes, and load the result model from the completed parent. See `references/aiida-aiidalab-workflow.md`.
- When developing or configuring new HPC codes, especially for Daint/ALPS, check whether setup/config repositories such as `aiidalab-empa-setup` and `aiidalab-alps-files` also need updates.
- Respect mature upstream projects such as `aiida-core`, `aiida-cp2k`, `aiida-qe`, and AiiDAlab core packages. Follow their style, public APIs, deprecation policy, and test expectations; avoid local hacks or broad dependency loosening.
- Keep PRs small and reviewable. Split unrelated app, workflow, visualization, dependency, and HPC setup changes.
- Prioritize realistic user impact when investigating bugs and reviewing PRs. Before recommending a fix or delaying a merge, identify who could encounter the failure and a plausible route through supported or reasonably foreseeable workflows. Explicitly label findings that require artificial test states and have no demonstrated real-world path as optional, non-blocking improvements; a reproducible failure alone does not establish practical importance. See `references/github-prs.md` for review wording and scope.
- **STRICT — Do not expand validation beyond the requested scope.** For branch switching, environment preparation, or manual-test setup with no code changes, stop after confirming exact revisions, refreshing only necessary installs, and running relevant runtime tests. Do not run repository-wide pre-commit, formatting, lint, build, documentation, or release tooling unless the user asks for PR/release readiness or the current work changed files those tools validate. Check existing CI before duplicating it locally. Before invoking any command that may bootstrap or compile an unrelated toolchain, establish why it is required; if unexpected compilation starts, stop immediately rather than diagnosing it unless that compilation is necessary for the requested outcome. See `references/github-prs.md`.
- **Canonical notebook sources are the development target.** Implement and validate fixes in the tracked notebook entry points and their imported app modules. Numbered AiiDAlab/Jupyter copies such as `name-0.ipynb` and `name-1.ipynb` are generated runtime artifacts, not maintained app variants. Do not edit, synchronize, or commit them as part of a fix unless the user explicitly requests recovering unique source from one.
- **Keep AiiDAlab pages free of nested output scrollbars.** Forms, plots, result tables, and diagnostics must expand in the normal page flow, using the page scrollbar. Apply the shared front-end layout fix to every canonical app entry point, including search, restart, and results; cell metadata alone is insufficient. This does not forbid scrolling within genuine input controls such as text editors or site selectors. See `references/aiida-aiidalab-workflow.md`.
- **STRICT — Protect AiiDAlab app-discovery roots during tests.** Test modules execute top-level code during pytest collection, even when collection later fails. Before and after any test or collection command in a checkout below `/home/jovyan/apps`, audit the discovery root with `scripts/audit_aiidalab_apps_root.py`; forbid import-time filesystem writes and any path derived from `Path.cwd().parent`. In shared instances, treat other active chats as concurrent writers. If pollution appears, preserve timestamps/inodes and correlate them with session commands before removing it.
- Do not declare work PR-ready until completing an affected-repository audit: identify every connected repository, inspect each full branch/PR diff and its untracked files, classify generated artifacts, and create, update, or explicitly identify every required companion PR. Recheck the authoritative GitHub PR file list after pushes or bot changes.
- Use meaningful branch names and commit messages that describe the work, such as `fix/upload-structure`, `bug/stm-vacuum-slice`, `feature/new-stm-viewer`, or `docs/git-naming-conventions`. Do not include `codex` anywhere in a branch name, regardless of capitalization, or mention Codex in commit messages.
- For PR descriptions and public comments, do not cite local PKs as durable evidence. Use environment versions, smoke-test commands, code paths, and qualitative test notes.
- Acknowledge Codex assistance in PR descriptions and other relevant accompanying text when Codex helped prepare the change, using wording such as: "Prepared with the assistance of Codex."
- Preserve each project's existing authorship, copyright, licence, contributor credits and funding acknowledgements when reusing or documenting code. Add AiiDA/AiiDAlab scientific credit separately and only for actual use; do not present independent tools as belonging to either platform. See the licensing and credit guidance in `references/github-prs.md`.
- Watch dirty worktrees. Never revert user changes or unrelated generated files.
- During long cross-repository/export tasks, answer incoming questions promptly and give brief progress updates (at least every five minutes, or the host's stricter cadence). Distinguish implementation, tests, live-schema rollout, commit/push and browser validation; a quiet tool failure is not a completed stage.
- **STRICT — Close the Git lifecycle after merge.** Once a PR is merged or closed and its content is verified on the target branch, inspect every linked worktree for uncommitted or unique changes, preserve anything still needed, then remove the obsolete worktree and delete its local and remote branch. Never assume GitHub removed local state; audit with `git worktree list`, `git branch -vv`, and the authoritative PR state. See `references/github-prs.md`.
- For reported bugs or proposed features, first analyze the situation and propose a concise action path. Then move toward focused branches, implementation, validation, and draft PRs when the change belongs in version control.

In assistant integration work, distinguish the developer skill installation, the catalog revision in the installed assistant's `skill-seed.json`, and the packages selected in that assistant user's **Skills** panel. Compare each against its own source. Consult the [release handoff](memory/topics/aiida-aiidalab-platform.md#december-2-catalog-delivery-and-november-release-baseline) when an older report describes this feature as a pending PR.

## Reference Routing

Read only the reference needed for the current task:

- AiiDA/AiiDAlab apps, dependency installs, notebooks, widgets, and provenance: `references/aiida-aiidalab-workflow.md`.
- openBIS/pyBIS schemas, identifiers, relationships, export identity, shared-object matching, CDXML reconstruction and structural search, and safe cleanup: `references/openbis-pybis.md`.
- Ubuntu Docker on Apple Silicon/ARM64, native-extension builds, and Conda cross-compilation traps: `references/ubuntu-arm64-builds.md`.
- Repository topology, cross-repository checks, and compatibility targets: `references/repository-ecosystem.md`.
- ORCA GUI, CASSCF/CASCI/Dyson/Kondo, IR/Raman and quantum-assisted energies: start with the installed app-owned guides and [the current GUI acceptance and noncontiguous-CAS handoff](memory/topics/aiida-aiidalab-platform.md#november-710-orca-gui-acceptance-and-noncontiguous-cas); use the [repository/task map](memory/README.md#work-and-repository-routing) for related projects. For native wavefunction roundtrips, read [identity and permutation checks](references/scientific-code-safety.md#native-orbital-roundtrips-and-active-space-identity).
- Scientific code, physical validity, reference reproducibility and numerical benchmarking: `references/scientific-code-safety.md`.
- CP2K molecular XPS/GAPW, full/half core holes and mixed AE/PP: read the [molecular XPS handoff](memory/topics/aiida-aiidalab-platform.md#cp2k-molecular-xps-and-surfaces-handoff-november-2026) and [spin conventions](memory/topics/spin-polarized-systems.md#cp2k-core-hole-spin-channels-november-2026); use `references/scientific-code-safety.md` for acceptance and convergence checks.
- CP2K STM/STS, skewed cells, cubes, and visualization assumptions: `references/cp2k-spm-tools.md`.
- Quantum ESPRESSO `pp.x`, QE property-plugin integration, PythonJob, Critic2, and post-processing viewers: `references/aiidalab-qe-pp.md`.
- Daint/ALPS codes, wrappers, uenvs, checkpoint/deadline checks, scratch migration and scheduler cleanup: `references/daint-alps.md`.
- Localhost ORCA, QE, Wannier90, SKEAF, Critic2, Phonopy, PythonJob, CP2K, Bader, STM/overlap/unfolding, PPAFM, and cubehandler codes for fast container development: `references/local-development-codes.md`.
- GitHub branches, draft PRs, comments, reviewers, and CI: `references/github-prs.md`.

## Living Memory

The `memory/` directory is the durable, cross-session record of work in this
ecosystem. The references above define operating procedures; memory records
historical decisions, implementation state, validation evidence, known
limitations, and open follow-ups.

Treat `update live memory` as a command. When the AI user says it:

1. Read `memory/README.md` and `memory/PORT_CHAT_PROMPT.md`.
2. Inspect all existing topics affected by the current chat.
3. If the chat was imported before, add only information that is new, corrected,
   superseded, or newly verified. Do not duplicate existing entries.
4. If the chat has not been imported, curate its durable information into the
   existing topics.
5. Ask for approval before creating a new topic.
6. Validate and show the proposed memory diff before committing or pushing,
   unless publication was already authorized.

When asked to include other chats, inventory the accessible user conversations
and shared handoff reports, deduplicate resumed segments, and read user-visible
messages and evidence. Exclude guardian/automatic-review threads and internal
reasoning. State which sources were accessible; do not imply access to every
desktop chat. Curate decisions and unresolved work rather than copying session
databases or transcripts. Never archive/delete chats as a side effect.

Check both Git source and installed skill before saying either is stale. The
installer normally copies files into the skills directory without `.git`;
that alone says nothing about synchronization. Compare file hashes with the
intended fetched commit, preserve dirty source worktrees, and distinguish a
validated local draft, installed copy, pushed branch and merged main. A chat
handoff is durably published only after the intended memory changes are on the
agreed remote branch.

Treat `check live memory` as a read-only command. When the AI user says it:

1. Read `memory/README.md`.
2. If no question is included, load the index and remain in memory-query mode
   for the next user question.
3. Read the topic files relevant to the question.
4. Use memory as historical context, not as an automatically current truth.
   Re-verify mutable facts when they affect the answer.
5. Identify conflicts, missing information, or superseded statements clearly.
6. Do not edit memory unless the AI user also invokes `update live memory`.

- Start with `memory/README.md`, then read only the topic files relevant to the
  task. A task may span and update several topics.
- Treat categories as navigation aids, not ownership boundaries. Cross-link
  related topics and keep the detailed fact in the topic that owns it.
- Verify mutable facts such as open PR state, branch heads, installed versions,
  configured codes, remote files, and scheduler availability before relying on
  them. Preserve the date and evidence of the last verification.
- Distinguish verified facts, decisions, hypotheses, and open questions. Do not
  turn an earlier diagnosis into a permanent fact without evidence.
- Use durable repository URLs, PRs, commit hashes, versions, code labels, and
  AiiDA UUIDs. Never store local AiiDA PKs as durable identifiers.
- Do not store credentials, tokens, private keys, or other secrets.
- Mark obsolete information as superseded and link to its replacement instead
  of silently deleting context that explains later decisions.
- If imported material does not fit an existing topic, propose the new category
  and wait for the AI user's approval before creating it.

When the AI user says that work is done for the day or otherwise closes a
session, update the relevant living-memory topics before considering the chat
disposable. Inspect the memory repository state first, work from the latest
intended remote base on a focused `docs/memory-*` branch, and never overwrite
unrelated memory changes. Record what changed, what was tested, what remains
open, and which earlier statements were superseded. Validate and show the
resulting diff before committing or pushing unless the user has already
explicitly requested publication.

## Useful Scripts

- `scripts/release_preflight.py`: build expected source from canonical commits and verify release/installation identity without application imports or scientific-state access. Required before PR-fix development and acceptance; see `references/release-preflight.md`.
- `scripts/aiidalab_env_report.py`: report the active Python/package environment and run `pip check`.
- `scripts/audit_aiidalab_apps_root.py`: instantiate every directory visible to the AiiDAlab home page and fail on malformed or accidental apps such as a top-level `logs/` directory. Run it immediately before and after tests in a deployed app checkout.
- `scripts/aiida_node_summary.py`: summarize supplied UUIDs/local PKs, or inventory all unfinished processes with `--unfinished`, without changing nodes. Reports pause flags, caller UUIDs and checkpoint presence; an unfinished process is not automatically a repair target. Prefer UUIDs; the script has no default identifiers.

Run scripts with the same Python/environment that the user wants to test. If a script fails because the active environment is not loaded, inspect the failure before changing packages.
