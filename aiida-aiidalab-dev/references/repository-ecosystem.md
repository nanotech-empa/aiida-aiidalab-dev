# Repository Ecosystem

## Typical Boundaries

- Workflow engines, CalcJobs, parsers, and provenance contracts typically live in plugin or workflow repositories such as `aiida-nanotech-empa`, `aiida-qe`, `aiida-cp2k`, or other domain packages.
- GUIs, notebooks, property plugins, and user-facing app flows typically live in AiiDAlab repositories such as `aiidalab-empa-surfaces`, `aiidalab-qe`, `aiidalab-qe-pp`, `aiidalab-openbis`, or similar apps.
- Shared widgets and UI building blocks may live in `aiidalab-widgets-base` or another common package.
- HPC setup, code registration, wrapper scripts, and site-specific configuration may live in setup/config repositories such as `aiidalab-empa-setup` and `aiidalab-alps-files`.

## Cross-Repository Checks

When modifying a workflow or plugin, check the connected GUI:

- Does the app import the moved/renamed class or entry point?
- Are all workflow inputs still exposed, validated, and given sensible defaults?
- Are output nodes, labels, extras, and provenance links still what the viewer/search notebook expects?
- Do dependency pins in the app still allow the workflow package version?

When modifying a GUI, check the connected workflow:

- Does the GUI submit real AiiDA WorkChains/CalcJobs for heavy work?
- Are GUI-only identifiers such as PKs converted to durable UUIDs or provenance inputs where needed?
- Does the workflow accept and store the metadata needed by search and viewer notebooks?
- Do viewer notebooks load completed outputs without rerunning heavy scientific work?

When modifying an AiiDAlab QE property plugin such as `aiidalab-qe-pp`:

- Verify the `aiidalab_qe.properties` entry point against the host `aiidalab-qe` extension API.
- Check settings models, submitted workflow inputs, result models, and viewers together.
- Confirm `pp.x`, PythonJob, and Critic2 code requirements in the actual target environment.
- Keep remote Python paths, code labels, computers, and environment setup out of reusable defaults.

When adding or changing an HPC code:

- Create distinguishable labels for experimental codes, e.g. `-skew`.
- Verify the code in AiiDA and smoke-test the wrapper on the target machine.
- Check whether `aiidalab-empa-setup` and `aiidalab-alps-files` need matching updates so future instances can configure the code reproducibly.

## Quantum ESPRESSO 5 Migration Boundary

For the current EMPA runtime line, build and submit new QE workflows only with
`aiida-quantumespresso` 5. Keep AQE 4 compatibility only in readers,
viewers, archive import/export, and other paths that consume historical nodes.
Do not add AQE 4 builder branches to every application merely because old
results must remain visible.

Audit these AQE 5 boundaries in every connected backend and app:

- `PwRelaxWorkChain` uses `base_relax` and optional `base_init_relax`;
  historical AQE 4 nodes used `base` and `base_final_scf`.
- `PwBandsWorkChain` no longer owns a relaxation namespace.
- QE namelist parameter keys validated by the plugin may change casing, such as
  DOS/PROJWFC `DeltaE` to `deltae`.
- AiiDA 2.8 restart/pause inputs are opt-in and may need explicit app defaults.
- Property plugins, workflow packages, result viewers, ELN exporters, and alpha
  dependency pins must be audited independently. A compatibility change in one
  repository is not evidence that the full app stack is ready.

## Mandatory PR-Readiness Audit

Before saying that cross-repository work is complete or PR-ready:

1. Enumerate every affected repository, including the workflow/backend, GUI/app, packaging or dependency owner, shared widgets, and setup/config or code-registration repository when applicable.
2. In each repository, compare the complete branch with its intended current PR base. Do not rely only on the files that became dirty during the current session.
3. Inspect tracked, staged, and untracked files. Classify runtime and test artifacts explicitly instead of assuming every new file belongs in the PR.
4. Verify that imports, entry points, dependency metadata, documentation, workflow inputs/outputs, provenance contracts, and code-registration/setup changes agree across repository boundaries. For modern EMPA work, check the support targets below and report outstanding CI/metadata alignment; do not silently broaden a focused PR to change unrelated packages.
5. Create or update every required companion PR and link the related PRs. If a companion change is still missing, report it as unfinished rather than declaring the work ready.

## Compatibility Targets

For EMPA-owned repositories covered by this playbook, use these default modern-line minimums, subject to an explicitly approved named exception:

- Python >=3.12.
- `aiida-core` >=2.9.4; core 2.9.4 is the selected owned modern CI target.
- AiiDAlab >=26.9.0 (release `v26.09.0`).

The core floor/CI target was explicitly revised on 2026-11-18; the other
modern-line targets retain their earlier policy. Align affected
CI matrices, tox/nox environments, constraints and classifiers in scoped
compatibility work; report discrepancies rather than assuming alignment.
Preserve the separate Python 3.9/AiiDA 2.6.3 compatibility releases, including
immutable legacy ELN v0.1.5 and openBIS v0.1.2, and respect mature upstream
support policies. Modern ELN source reporting 0.1.5 metadata is not the same
artifact as the frozen legacy release.

### Superseded EMPA migration window

For the CP2K/backend/Surfaces/Nanoribbons and CDXML series discussed in the
October 2026 release preparation, the user retained Python >=3.12 and
`aiida-core>=2.8,<3`; the apps target AiiDAlab >=26.9 and ipywidgets 8.
This includes aiida-cp2k #231/#234, Surfaces #326/#327, Nanoribbons #85,
and EMPA widgets #10-12. The November 18 user decision superseded this window
for the owned modern line. The former 2.8/2.9 CI results remain historical
compatibility evidence; do not restore those targets from an older branch.
Standalone cp2k-spm-tools retains its own Python >=3.11 policy.

The modern application release need not preserve Python 3.9/core 2.6.3 support.
Preserve suitable existing release tags and make them easy to find instead.
Verify their declared requirements separately from an actual old-runtime test,
dependency/environment freeze, or production deployment. A source tag alone
does not freeze dependencies or AiiDA storage. The selected versions and
remaining release gates are in
[the October 14 platform record](../memory/topics/aiida-aiidalab-platform.md#october-14-empa-merge-preparation-and-legacy-versions).

Before changing requirements, state the intended matrix:

- AiiDAlab version range.
- ipywidgets major version.
- Relevant plugin/app versions.
- External code and post-processing versions, such as Quantum ESPRESSO, CP2K, Critic2, cp2k-spm-tools, or aiidalab-qe-pp.

Discuss other requirement changes, such as moving to ipywidgets 8 only or raising an app/plugin minimum. Keep compatibility changes minimal and local to the packages that need them.

## Mature Repository Style

For highly developed upstream repositories such as `aiida-core`, `aiida-cp2k`, `aiida-qe`, AiiDAlab core packages, and widely used shared widgets:

- Read local contribution patterns before editing.
- Prefer public APIs and established extension points.
- Add or update tests for behavior changes.
- Avoid monkey patches, local environment assumptions, and broad dependency loosening.
- Keep scientific behavior, provenance behavior, and UI behavior separate in commits when practical.
