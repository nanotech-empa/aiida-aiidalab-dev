# ELN and openBIS Integration

- **Status:** Development schema provisioned; schema-aligned simulation exchange is in draft PR #120; startup PR #114 remains open
- **Last updated:** 2026-09-03
- **Last verified:** 2026-09-03 for openBIS schema/menu state and PR heads; 2026-05-22 for the original integration test
- **Related topics:** [platform and repositories](aiida-aiidalab-platform.md)

## Repository Map

- ELN connector app: [`aiidalab/aiidalab-eln`](https://github.com/aiidalab/aiidalab-eln)
- openBIS app: [`nanotech-empa/aiidalab-openbis`](https://github.com/nanotech-empa/aiidalab-openbis)
- shared ELN widgets: [`aiidalab/aiidalab-widgets-base`](https://github.com/aiidalab/aiidalab-widgets-base)

## Durable Compatibility Decisions

- The openBIS app requires `aiidalab-eln>=0.1.4`; version 0.1.3 predates the
  required openBIS connector.
- `aiidalab-eln` 0.1.4 was released on 2026-05-22 and remains the latest release
  as of 2026-07-30.
- The widgets-base ELN implementation no longer needs a local
  `requests_cache.disabled()` workaround when used with a sufficiently recent
  AiiDAlab release.
- As of the July 2026 openBIS testing work, the compatibility target is
  ipywidgets 8. The earlier attempt to retain ipywidgets 7 behavior was
  superseded because the app will only be used from ipywidgets 8 onward.
  Simpler ipywidgets 8 constructs such as assigning `accordion.titles` are
  acceptable.
- The 2026-07-30 stale-action-icon fix in the register-preparation widgets was
  intentionally kept source-compatible with Python 3.9 and ipywidgets 7 APIs:
  it uses `Accordion.children`, `Accordion.set_title(...)`,
  `Accordion.selected_index = None`, and standard widget observers. This was
  verified by code/API inspection rather than by running a Python 3.9 /
  ipywidgets 7 environment. The broader app compatibility target above remains
  ipywidgets 8 unless maintainers decide otherwise.
- The schema-aligned simulation exchange in `aiidalab-openbis#120` has an
  explicit temporary compatibility requirement: keep Python 3.9 source
  compatibility while also testing in the current Python 3.12 AiiDAlab
  environment. Do not fold in the separate Python-3.12 migration branch yet;
  reconcile it later as an intentional follow-up.
- The simulation exchange contract is the new ten-type schema only. There is no
  requirement to import or export legacy `PDOS`, `STM_SIMULATION`,
  `GEOMETRY_OPTIMIZATION`, or `SPM` objects. `DOS` carries the PDOS distinction,
  UK-spelled `GEOMETRY_OPTIMISATION` is canonical, and `SPM_SIMULATION` covers
  simulated-probe-microscopy results without conflating them with experiments.
- Importing an AiiDA-backed simulation restores the archive and its connected
  provenance graph. It does not install missing AiiDA plugins, apps, viewers,
  executables, or authentication; those remain the AiiDAlab user's
  responsibility. An `UNCLASSIFIED_SIMULATION` is importable when it links an
  `AIIDA_NODE`; any simulation without that link is data-only and exposes its
  non-preview datasets for download instead.

## Implemented Work

[`aiidalab-widgets-base#751`](https://github.com/aiidalab/aiidalab-widgets-base/pull/751)
was merged. It removes the requests-cache workaround and dependency and was
validated together with openBIS in the real AiiDAlab instance.

[`aiidalab-eln#89`](https://github.com/aiidalab/aiidalab-eln/pull/89) was merged
on 2026-05-26. It fixes the configure-ELN widget connection message. Its CI
debugging on 2026-05-23 is also durable context: the original failing check was
not a hook failure but `pre-commit/action@v2.0.0` failing at GitHub cache lookup
with `getCacheEntry failed: Our services aren't available right now`. Commit
[`155c13f`](https://github.com/aiidalab/aiidalab-eln/commit/155c13f03da47ef7cb8cde6ca6ebe32fb5820646)
replaced that old action with `actions/checkout@v4`, `actions/setup-python@v5`,
`python -m pip install pre-commit`, and `pre-commit run --all-files`. Once that
transient/cache failure was removed, CI exposed a real merge-result flake8
failure: `F821 undefined name 'PCA'` in `aiidalab_eln/openbis/__init__.py`.
The PR branch had to merge current `main`, whose `#88` had removed the
`sklearn` import, and commit
[`96dabec`](https://github.com/aiidalab/aiidalab-eln/commit/96dabec52af8b244b223e5ce53a0c43194a33d83)
restored `from sklearn.decomposition import PCA`. GitHub Actions run #332 for
commit `96dabec` completed successfully.

[`aiidalab-openbis#114`](https://github.com/nanotech-empa/aiidalab-openbis/pull/114)
remains open. On 2026-07-30 it was verified with head branch
`fix-package-discovery-py312` at commit
[`2b91a2c`](https://github.com/nanotech-empa/aiidalab-openbis/commit/2b91a2c84c6b773df98445ec30a6eefa371b5b2a)
(`Harden accordion title updates`). Its accumulated fixes include:

- Correct setuptools discovery with `packages = find:` so `aiida_openbis` is
  importable after editable installation.
- Require `aiidalab-eln>=0.1.4`.
- Create `logs/` before writing `logs/upload_logs.pid`.
- Use a relative import for the sibling `custom_widgets` module.
- Assign accordion children before titles and guard title updates during widget
  state loading, avoiding ipywidgets 8 `IndexError` failures.
- Additional guards for preparation actions, observables, stale icons, and
  dropdown/title updates discovered during later ipywidgets 8 testing.
- Initialize experiment/sample-selection dropdowns explicitly with the sentinel
  value `"-1"` when the placeholder row should be shown. ipywidgets 7 selected
  that option implicitly in some cases, but ipywidgets 8.1.8 did not.
- Replace stale title-clearing loops with direct `children = []` and
  `titles = ()` resets, and rebuild accordion titles from remaining widgets
  after removal.
- Fabio Lopes reported a specific stale-title reproduction in the
  register-preparation tab: add a process step, select/create an instrument,
  add an action such as annealing so the process-step title is populated, remove
  the process step, then add a new process step. The new step must not inherit
  the removed title. The durable fix is the same PR #114 title hardening:
  clear old accordion titles before replacing children, then rebuild titles
  from the remaining or newly added widgets.
- A later register-preparation action-icon repro was verified by the AI user as
  working after the stale icon prefix was made a derived state: process-step
  icon brackets are recomputed from the live action widgets when an action type
  changes or an action is removed, and empty accordions clear their selected
  index. PR #114 head was re-verified on 2026-07-30 as
  [`2b91a2c`](https://github.com/nanotech-empa/aiidalab-openbis/commit/2b91a2c84c6b773df98445ec30a6eefa371b5b2a).

The companion documentation branch `add-openbis-simulation-objects` contains
commit
[`c9e6765`](https://github.com/nanotech-empa/aiidalab-openbis/commit/c9e6765)
(`Add openBIS simulation object type draft`), which started the
`docs/simulation_object_types.md` specification. **Superseded on 2026-09-03:**
the schema document, provisioning code, and implementation are now integrated
and extended in `aiidalab-openbis#120`; use that PR rather than the standalone
draft branch for current review.

### Schema-aligned simulation exchange

Draft [`aiidalab-openbis#120`](https://github.com/nanotech-empa/aiidalab-openbis/pull/120)
targets `master` from `feature/aiidalabexports`. On 2026-09-03 it was open,
mergeable, and at commit
[`eaafc8b`](https://github.com/nanotech-empa/aiidalab-openbis/commit/eaafc8bc355a5483308d94b51f5f44da515d479f)
(`Harden simulation imports and data downloads`). Its current schema defines:

- `ENERGY_CALCULATION`
- `GEOMETRY_OPTIMISATION`
- `BAND_STRUCTURE`
- `CHARGE_ANALYSIS`
- `DOS`
- `REACTION_BARRIER`
- `SPM_SIMULATION`
- `VIBRATIONAL_SPECTROSCOPY`
- `MOLECULAR_DYNAMICS`
- `UNCLASSIFIED_SIMULATION`

The PR adds an auditable provisioning script and schema documentation. The
provisioner reuses compatible property and object types, refuses unsafe
replacement when existing instances would be affected, and removes only the
explicit obsolete aliases. During development the AI user explicitly approved
correcting `CHARGE` to a floating-point property and `AIIDA_NODE` to the schema
definition. Existing unrelated property types and `ELN_SETTINGS` values must
not be modified.

The export preflight resolves AiiDA provenance against openBIS `CODE`,
`COMPUTER`, and `EXECUTABLE` records before creating simulation results:

- A normalized openBIS code name must occur in the AiiDA Code label.
- A computer can match the AiiDA Computer label or, as a fallback, its
  description. This permits descriptive local labels such as the Empa MacBook
  Pro 7723 record without rewriting AiiDA nodes.
- An executable is preferentially identified by the AiiDA Code UUID, then by
  its linked code, computer, executable path, plugin entry point, and label.
- Existing unambiguous matches are reused. Missing or ambiguous matches are
  shown to the user, who can select an existing object or explicitly create the
  missing record. Export must never silently duplicate a matched provenance
  object.

The configured collection boundaries are:

- open-source software:
  `/LAB205_SOFTWARE/COMPUTATIONAL_SIMULATIONS/OPEN_SOURCE_SOFTWARE_COLLECTION`
- custom software:
  `/LAB205_SOFTWARE/COMPUTATIONAL_SIMULATIONS/CUSTOM_CODE_COLLECTION`
- proprietary software:
  `/LAB205_SOFTWARE/COMPUTATIONAL_SIMULATIONS/PROPRIETARY_SOFTWARE_COLLECTION`
- executables:
  `/LAB205_SOFTWARE/COMPUTATIONAL_SIMULATIONS/COMPUTATIONAL_SIMULATIONS_EXP_1`
- computers:
  `/LAB205_SOFTWARE/COMPUTATIONAL_SIMULATIONS/COMPUTATIONAL_SIMULATIONS_EXP_2`

The development instance was seeded for matching tests with code records for
CP2K, Quantum ESPRESSO, LAMMPS, ORCA, Gaussian, cubehandler, and stm, plus
computer records for Daint/ALPS at CSCS and one MacBook Pro 7723 at Empa. A
duplicate MacBook record was removed during setup. These are shared provenance
records and should be reused across repeat simulation-export tests.

Each successful export stores one AiiDA archive behind an `AIIDA_NODE`, links
the resulting simulation objects to that node and their resolved executables,
and preserves the scientific parent/child graph through atomistic models.
Repeated export is idempotent at the archive level: if the workchain UUID is
already represented by an `AIIDA_NODE`, the exporter skips a second export.
JSON-valued quantity properties are serialized to strings before pyBIS sends
them because openBIS JSON properties do not accept a raw Python mapping through
this API path.

The import UI uses the unique simulation permID as each selection value and
labels results as AiiDA-backed or data-only. Selected results are grouped by
unique `AIIDA_NODE`, so multiple results linked to one archive trigger one
archive import. AiiDA then performs UUID-based deduplication while restoring the
full connected provenance graph; importing a higher-level SPM result may
therefore also restore its geometry optimization and connected calculations.
Archives are downloaded into a temporary directory, imported with `verdi
archive import`, and cleaned automatically. The separate data-download action
downloads non-preview datasets from data-only simulations, deduplicates shared
datasets, provides direct browser links to original files such as tar archives,
and removes temporary downloads after ten minutes.

## Configuration Boundary

`connect_openbis_aiida()` expects the user-level ELN configuration file
`~/.aiidalab/aiidalab-eln-config.json`. A missing file means the ELN connection
has not yet been configured; it is not fixed by moving source checkouts between
`opt/` and `apps/`. The appropriate ELN/configuration app must create it.

This is an external setup step and should be documented only after confirming
the intended user procedure with the application maintainers.

## Validation Evidence

The original end-to-end test used:

- Python 3.12.11.
- AiiDA 2.8.0.
- AiiDAlab 26.5.2.
- ipywidgets 8.1.8.
- widgets-base PR #751 editable checkout.
- `aiidalab-eln` 0.1.4 editable checkout.
- `pybis` 6.9.1.0rc1.

Validated behaviors included:

- `pip check` with no broken requirements.
- Imports of `pybis`, `aiidalab_widgets_base`, and `aiida_openbis` from their
  intended editable paths.
- Notebook imports of `create_samples_widget`,
  `sample_preparation_widgets`, and `utils`.
- Accordion children/title creation under ipywidgets 8.
- Valid JSON for the modified home notebook.
- Later PR #114 hardening checks on 2026-07-28 included
  `python -m compileall src/sample_preparation_widgets.py src/widgets.py`,
  import smoke tests for both modules, and a small ipywidgets accordion
  `children`/`titles` reset smoke test.
- The Fabio stale-title reproduction was checked with a focused widget-level
  smoke test: after a process-step title like `[A] Annealing 1` was removed,
  the accordion titles became empty, and adding a fresh process step produced
  an empty title rather than reusing the previous one.
- The related stale annealing/fire-icon action-prefix fix was additionally
  user-verified in the live UI on 2026-07-30. Local validation in this chat was
  limited to `python -m compileall apps/aiidalab-openbis/src/sample_preparation_widgets.py`
  and `git diff --check -- src/sample_preparation_widgets.py`; `flake8` was not
  available in the active environment.
- For `aiidalab-eln#89`, local `pre-commit run --all-files` passed after the
  workflow and `PCA` import fixes, and GitHub Actions run #332 passed on the
  PR head `96dabec`.

Validation for `aiidalab-openbis#120` on 2026-09-03 included:

- `pytest -q tests/test_aiida_utils.py tests/test_simulations_widgets.py`: 30
  passed, with one unrelated `pytz` deprecation warning.
- The changed Python files compiled with both Python 3.9.23 and Python 3.12.
- Black's check passed and `python -m pip check` reported no broken
  requirements. Ruff retained only five pre-existing findings outside the new
  implementation.
- The full legacy test collection remains blocked by `tests/test_watchdog.py`,
  which depends on a private `config.json` and obsolete hard-coded paths; this
  is not a failure of the focused simulation tests.
- A development export with AiiDA UUID
  `a37346c2-a134-4428-b572-1adddd9d50e7` produced one archive-backed node and a
  connected new-schema graph containing geometry optimisation, band structure,
  and two DOS results. Traversal from both linked material roots found all four
  results and grouped them into one archive import.
- The downloaded archive reported current format `main_0001`, created by AiiDA
  2.8.0. `verdi archive import --dry-run` succeeded and skipped the existing
  UUID-identical entities, confirming that repeat archive import does not
  duplicate AiiDA provenance or modify profile storage during the dry run.
- A read-only schema audit on the development openBIS instance returned no
  errors, reused all ten simulation types, and confirmed obsolete
  `GEOMETRY_OPTIMIZATION` and `SPM` aliases were absent.
- A separate read-only check confirmed `SHOW = true` and `SHOW_ON_NAV = true`
  for all ten simulation object types. Only those two leaf values were intended
  to change; other `GENERAL_ELN_SETTINGS` content remains out of scope.

## Known Failure Modes

- `FileNotFoundError` for `~/.aiidalab/aiidalab-eln-config.json`: ELN not yet
  configured.
- `FileNotFoundError` for `logs/upload_logs.pid`: startup notebook did not create
  the directory; addressed in PR #114.
- `ModuleNotFoundError: custom_widgets`: non-relative sibling import; addressed
  in PR #114.
- `IndexError` in `Accordion.set_title`: titles assigned before children or
  during transient ipywidgets 8 state; addressed and hardened in PR #114.
- Stale accordion titles after removing and re-adding register-preparation
  process steps: title metadata can outlive direct child replacement unless old
  titles are cleared and rebuilt from the current widget list; addressed in
  PR #114.
- `Dropdown` placeholder not visible on the register-preparation tab under
  ipywidgets 8.1.8: addressed by explicitly setting the sentinel value `"-1"`
  when initializing or reloading selection dropdowns.
- Truth-testing openBIS result collections can be unsafe when the object
  implements array-like semantics; use an explicit length check, for example
  `len(observables_ids) > 0`, when deciding whether observables exist.
- Passing a Python dictionary directly to an openBIS JSON property caused
  `class java.util.HashMap cannot be cast to class java.lang.String`. Serialize
  structured quantity payloads with `json.dumps(...)` before saving; this is
  fixed in `aiidalab-openbis#120`.
- An export is not transactional across all openBIS objects and datasets. A
  failure after creating the archive or atomistic model can leave a partial
  graph. The development-test partial objects were soft-deleted before retry;
  future cleanup must remain narrowly scoped and must preserve shared
  `CODE`/`COMPUTER`/`EXECUTABLE` records.
- `ElnConfigureWidget` is not exported by the installed
  `aiidalab-widgets-base` 3.0.0a3. The supported configuration UI comes from the
  `aiidalab-eln` app; do not restore the removed widgets-base import.

## Open Follow-Ups

- PR #114 is intentionally waiting for the broader AiiDAlab upgrade according
  to the latest collaborator review. Re-check its base and accumulated diff
  before merging.
- Fabio's simplification branch
  [`fix-ipywidgets-compatibilities`](https://github.com/nanotech-empa/aiidalab-openbis/tree/fix-ipywidgets-compatibilities)
  should be compared against `fix-package-discovery-py312` before replacing the
  known-good branch. The July 2026 local decision was to continue with the
  known-good branch and simplify only where ipywidgets 7 compatibility logic
  was no longer needed.
- Remove generated numbered home notebooks from local worktrees; do not commit
  them.
- Confirm and document the official ELN configuration procedure with the app
  maintainers before presenting the missing config file as an app instruction.
- Complete manual round-trip testing of the new import interface, including one
  AiiDA-backed selection, one `UNCLASSIFIED_SIMULATION` with an archive, and one
  data-only simulation with an attached tar file.
- Keep `aiidalab-openbis#120` draft until the manual export/import loop and
  narrowly scoped repeat-test cleanup have been exercised. Review partial
  export cleanup/rollback behavior before treating export as transactional.
- Reconcile `feature/aiidalabexports` with the Python-3.12 migration branch only
  after the current Python 3.9 compatibility requirement is intentionally
  retired; do not combine them during the present review.
- Continue excluding generated notebook copies such as `0_home-0.ipynb` and
  `3_import_export_simulations-0.ipynb` from commits.

## Update History

- **2026-07-30:** Initial import; PR and release states re-verified.
- **2026-07-30:** Added July 2026 `aiidalab-openbis#114` ipywidgets 8 bugfix
  details, the decision to drop ipywidgets 7 compatibility, validation
  evidence, and the simulation-object draft branch reference.
- **2026-07-30:** Added the durable `aiidalab-eln#89` CI failure chain and
  Fabio Lopes's register-preparation stale-title reproduction/fix evidence.
- **2026-07-30:** Added the follow-up register-preparation stale action-icon
  verification and the source-level Python 3.9/ipywidgets 7 compatibility note
  for that specific fix.
- **2026-09-03:** Added the new simulation schema contract, interactive
  code/computer/executable resolution, archive import and data-download
  semantics, development openBIS provisioning, PR #120 state, Python 3.9/3.12
  validation, known partial-export failure boundary, and open round-trip work.
