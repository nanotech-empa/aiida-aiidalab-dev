# AiiDA/AiiDAlab Platform and Repositories

- **Status:** Active development ecosystem
- **Last updated:** 2026-07-30
- **Last verified:** 2026-07-30
- **Related topics:** [ELN/openBIS](eln-openbis.md), [QE unfolding](qe-banduppy-unfolding.md), [CP2K unfolding](cp2k-unfolding-sparse-overlap.md), [CP2K SPM](cp2k-spm-skew-cells.md), [spin systems](spin-polarized-systems.md)

## Verified Runtime Baseline

The real AiiDAlab instance reported the following on 2026-07-30:

- Python `/opt/conda/bin/python3`, version 3.12.11.
- `aiida-core` 2.8.0.
- `aiidalab` 26.5.2.
- `ipywidgets` 8.1.8.
- `aiidalab-widgets-base` 3.0.0a3 from an editable checkout.
- `aiida-nanotech-empa` 1.0.0 from an editable checkout.
- `aiidalab-qe` 26.4.0 from an editable checkout.
- `aiidalab-qe-pp` 0.1.10 from an editable checkout.
- `cp2k-spm-tools` 1.5.0 from an editable checkout.
- `pip check`: no broken requirements.

This is a dated observation, not a permanent environment guarantee. Run
`scripts/aiidalab_env_report.py` before compatibility or dependency work.

## Durable Decisions

- Test instance integration in the actual notebook/kernel environment. Do not
  hide conflicts in a temporary virtual environment.
- EMPA application work targets Python 3.12 and AiiDA 2.8 unless a mature
  upstream project has a different explicit policy.
- AiiDA workflow and CalcJob logic belongs in plugin repositories such as
  `aiida-nanotech-empa`, `aiida-qe`, or `aiida-cp2k`. Submission, search, and
  visualization belong in the connected AiiDAlab app.
- Workflow and GUI changes require a cross-repository audit. Daint code changes
  may also require updates in `aiidalab-empa-setup` and
  `aiidalab-alps-files`.
- A user-facing PK may be accepted as a local lookup convenience, but durable
  provenance must use connected AiiDA data nodes and UUIDs. Never rewrite
  existing nodes to retrofit provenance.
- Standard AiiDAlab widgets should be reused for code selection, resources,
  walltime, nodes, MPI tasks, and threads. Do not create app-specific copies of
  established controls without a demonstrated gap.
- Numbered notebooks created by Jupyter or Appmode, for example
  `0_home-0.ipynb`, are test artifacts unless proven otherwise.

## Repository and PR Context

### Widgets-base and Python 3.12

On 2026-07-30, the local `aiidalab-widgets-base` checkout was verified on
branch `feature/persist-viewer-representations-in-extras` at commit `dbf6b85`,
based after tag `v3.0.0a3`. That checkout includes
`Remove BandsDataViewer and bokeh dependency (#734)` at commit `b85bf01`; its
`setup.cfg` no longer contains `bokeh` or an explicit `numpy` requirement. The
active environment at that verification used NumPy 2.5.1, Bokeh 3.9.0,
`pythtb` 2.x, and `aiidalab-widgets-base` 3.0.0a3, and `pip check` reported no
broken requirements. Treat earlier observations from the same chat about a
transient `numpy2-bokeh3` branch and NumPy 2.4.6 conflicts with
`cp2k-spm-tools`/`cp2k-output-tools` as superseded by this later verification;
the durable point is that the current widgets-base line has removed the old
Bokeh 2.4 dependency path rather than requiring a long-term local Bokeh 3 pin.

[`aiidalab-widgets-base#751`](https://github.com/aiidalab/aiidalab-widgets-base/pull/751)
removed the obsolete `requests_cache.disabled()` wrapper from ELN connections,
removed the corresponding extra dependency, and raised the AiiDAlab floor. It
was tested in the real Python 3.12/AiiDA 2.8/ipywidgets 8 instance with openBIS
and merged on 2026-05-22.

[`aiidalab-widgets-base#734`](https://github.com/aiidalab/aiidalab-widgets-base/pull/734)
removed `BandsDataViewer` and the `bokeh` dependency. The local post-`v3.0.0a3`
checkout verified on 2026-07-30 contains that removal. This is the small but
important NumPy-2-era compatibility point remembered from earlier QE-related
discussions: the fix was not a scientific QE workflow change, but removal of
the obsolete Bokeh-based viewer/dependency path from widgets-base.

### QE app compatibility work

[`aiidalab-qe#1512`](https://github.com/aiidalab/aiidalab-qe/pull/1512)
remains open as of 2026-07-30. It targets the Python 3.12/AiiDA 2.8/Notebook 7
via nbclassic stack and is based on branch `aiida-core-2.8-py312`, whose remote
head was verified as `b74142ae02420f5ce9a5510daad56c7ae4ee113d`. The PR is no
longer draft but was merge-conflicted (`mergeStateStatus: DIRTY`) when checked
on 2026-07-30.

Durable changes and validations from the porting session:

- Editable installation with `python -m pip install -e . --no-deps` was
  verified in the Python 3.12/AiiDA 2.8 container, and `QeApp` imported from the
  live checkout.
- A plain Si bulk QE-app workflow smoke test completed manually in the
  Python 3.12/AiiDA 2.8 environment.
- The `aiida-wannier90-workflows` `projwfcbands` validator needed an adapter
  for the AiiDA 2.8/plumpy validator signature. The app otherwise raised
  `TypeError: validate_inputs() missing 1 required positional argument`.
- Plugin submission logic in `QeAppWorkChain.get_builder_from_protocol()` had to
  use the selected property list robustly under AiiDA 2.8; otherwise selected
  plugins could be skipped or empty namespaces could validate incorrectly.
- A process-tree import-time plugin metadata lookup caused entry-point loading
  while the electronic-structure plugin was only partially initialized. The fix
  was to keep the public `TITLE_MAPPING` constant and lazy-load only the
  plugin-provided title extensions.
- CI integration tests for the Python 3.12 branch were moved to nbclassic and
  made responsible for notebook/container readiness instead of depending on the
  Docker compose health check.
- Docker image setup needed direct `aiida_bader.utils.install_pseudos()` after
  loading the AiiDA profile; invoking the old post-install module command was
  not robust in the new image.

Daniel Hollas asked that AiiDA-core-2.8-specific fixes also be offered as a
separate Python 3.9-compatible PR, because the intended near-term AiiDA 2.8
image line may still use Python 3.9. The chosen strategy is a branch from
current `main`, not from the Python 3.12 branch, then cherry-pick only narrow
AiiDA 2.8 fixes and keep `python_requires >=3.9`. Branch
`aiida-core-2.8-py39` exists on the remote and was verified on 2026-07-30 at
`992da5e3d0a6ea628903d21d88edb6cfbab0aeff`; no open PR existed for that head
branch at that time. It has already advanced beyond the initial two commits and
should be inspected before opening a PR.

Do not assume #1512 can be used as the base for the Python 3.9 PR. It contains
Python 3.12-only dependency, Docker, nbclassic, and integration-test work that
Daniel explicitly wanted separated.

### PythTB tight-binding AiiDAlab prototype

A new local prototype app was built under `/home/jovyan/apps/aiidalab-tb` from
the earlier `PythTB_widgets_corrected.ipynb` notebook. It is not yet recorded as
a GitHub PR. The app now has package-style files (`setup.cfg`, `setup.py`,
`start.py`, `tb.ipynb`, and the `aiidalab_tb` package) and targets Python >=3.12,
ipywidgets 8, and `pythtb>=2.0`. The direct NumPy dependency is intentionally
unpinned in the app; PythTB declares its own NumPy requirement.

The structure input design intentionally stays independent of
`surfaces_tools.InputDetails`: it uses `aiidalab-widgets-base`
`StructureManagerWidget` with computer upload, AiiDA database browser, basic
structure/cell editors, and the EMPA CDXML uploader. The app derives finite/1D/2D
state directly from the selected ASE `Atoms.pbc`, disables k-path controls for
finite molecules, enables the current `G-X-G` path only for 1D periodic systems,
and marks 2D paths unavailable until a 2D high-symmetry path implementation
exists. Structure changes clear previous plots and cached model/k-path state,
reset band and k indices, and re-apply dimensionality-dependent controls. The
notebook includes the standard Jupyter output-area scroll override to avoid
nested output scroll boxes.

PythTB 2 requires finite systems to omit the hopping lattice vector (`ind_R`);
the app therefore passes `None` for finite hoppings and translation vectors only
for periodic hoppings. Regression tests cover finite hopping, finite Hubbard
mean-field, k-path shape handling, and spin-balanced occupation. On 2026-07-30,
`pytest -q /home/jovyan/apps/aiidalab-tb/tests` passed with 11 tests under
NumPy 2.5.1/PythTB 2.x, with only ASE/NumPy 2.5 deprecation warnings about
setting ndarray shape.

### EMPA app and workflow compatibility ports

The early Python 3.12/AiiDA 2.8 EMPA compatibility session used editable
checkouts under `/home/jovyan/opt` and `/home/jovyan/apps`, including
`aiida-nanotech-empa`, `aiidalab-widgets-empa`, `aiidalab-empa-surfaces`, and
`aiidalab-empa-nanoribbons`. Local AiiDA PKs from that session were useful only
for live debugging and are not durable provenance.

Durable outcomes and decisions:

- `aiida-nanotech-empa` started from branch `aiida-core-2.8`; commit `87ca7b5`
  only raised metadata compatibility to `aiida-core>=2.8,<3.0.0` and bumped the
  package version to `1.0.0b13`. Runtime/API fixes were still expected after
  that metadata-only commit.
- For AiiDA 2.8, CP2K workchains using `BaseRestartWorkChain` should be audited
  case-by-case. A desirable new behavior is to pause on unhandled failures where
  scientifically meaningful recovery may require user intervention, rather than
  aborting immediately.
- Notebook 7 alone is not the desired user interface for the EMPA apps; the
  classic interface through nbclassic is a hard requirement for these tests.
- The nanoribbons app needed the QE executables/codes installed by the QE app
  style setup. The code labels used in the test environment included QE 7.4
  labels such as `pw-7.4@localhost`, `pp-7.4@localhost`, and
  `projwfc-7.4@localhost`, with the QE code prepend script activating the
  `quantum-espresso-7.4` conda environment and setting `OMP_NUM_THREADS=1`.
- The nanoribbon submission UI should not allow submission when the configured
  pseudo family is absent. It should show install instructions and allow the
  user to select a different installed pseudo family. This requirement came from
  a failed example lookup for `SSSP/1.2/PBE/efficiency`.
- For mature upstream work such as `aiidalab-qe`, split support lines by their
  actual target: a narrow Python 3.9/AiiDA 2.8 compatibility PR and a separate
  Python 3.12/Notebook 7/nbclassic PR. For EMPA-owned apps, the porting target
  remains Python 3.12/AiiDA 2.8 unless explicitly changed.

### AiiDAlab home control page

[`aiidalab-home#156`](https://github.com/aiidalab/aiidalab-home/pull/156) is an
open draft. Installing its Python checkout alone did not make the new control
page visible in the running home screen. The remaining integration likely
involves the home app or Docker image/runtime composition rather than a simple
editable install. This was a personal test only; no follow-up ownership was
assumed.

### Surfaces stacked branches

The `aiidalab-empa-surfaces` compatibility work is split into a stacked PR
series beginning at PR #280. CP2K unfolding is introduced in
[`#284`](https://github.com/nanotech-empa/aiidalab-empa-surfaces/pull/284)
and projections/spin viewer work follows in
[`#285`](https://github.com/nanotech-empa/aiidalab-empa-surfaces/pull/285).

A reproduction session temporarily switched the app to the standalone #284
branch. That branch's viewer calls `_plot()` with `energies` undefined and
raises `NameError`; the later #285 refactor defines the values inside
`_draw_unfolding_axis()` and works. The local app was restored to the full
stacked feature branch on 2026-07-29. PR #284 still needs a minimal standalone
fix because every PR in a stack must work against its declared base.

## Failure Patterns Worth Remembering

- Editable installation can appear successful while package discovery is wrong;
  always smoke-import the installed module and print its path.
- A daemon restart can be required after installing new AiiDA entry points.
- App imports can be clean before editable installation but reveal circular
  entry-point loading after the package is installed. Smoke-import both the app
  entry point and deeper workflow/plugin entry points.
- An app card or page not appearing after editable installation may be a Docker
  image/home-app integration issue, not a Python import problem.
- Appmode may execute clean checked-in notebooks differently from numbered
  Jupyter copies. Check the branch and source notebook before diagnosing cache.
- Never switch an app to an isolated stacked-PR base and assume later viewer
  fixes remain present.
- ipywidgets 8 can notify observers while a widget is being initialized and
  before it has been inserted into an `Accordion`. Guard title updates by
  checking the child index, or assign `children` before `titles`. When clearing
  accordions, clear `children` and `titles` directly instead of looping over
  stale indices.
- `pre-commit/action@v2.0.0` can fail before hooks run because of GitHub cache
  service errors; in `aiidalab-eln#89` the message was `getCacheEntry failed:
  Our services aren't available right now`. Replacing the action with explicit
  install/run steps exposed the real hook failure in the merge result. When CI
  fails in action plumbing, inspect logs before changing application code.

## Open Follow-Ups

- Fix the standalone CP2K unfolding viewer in surfaces PR #284.
- Continue splitting `aiidalab-qe#1512` according to review feedback.
- Inspect and test the already advanced `aiida-core-2.8-py39` branch in a real
  Python 3.9/AiiDA 2.8 environment before opening its focused PR.
- Continue the EMPA compatibility audit with current branch/PR state rather than
  relying on local PKs or the older metadata-only compatibility commits.
- Revisit `aiidalab-home#156` only if personal Docker-image testing is still
  needed.
- Before merging any stacked EMPA series, verify every intermediate PR against
  its declared base and then verify the complete stack.

## Update History

- **2026-07-30:** Initial import from the long-running AiiDA/AiiDAlab development
  chat; current runtime and mutable PR states were re-checked.
- **2026-07-30:** Added widgets-base #734 as the remembered NumPy 2/Bokeh
  compatibility fix and generalized the ipywidgets 8 accordion failure pattern.
- **2026-07-30:** Imported durable QE-app branch-splitting decisions, verified
  current heads for `aiida-core-2.8-py312` and `aiida-core-2.8-py39`, and added
  EMPA app/workflow porting decisions from the Python 3.12/AiiDA 2.8 session.
- **2026-07-30:** Added the `aiidalab-eln#89` pre-commit action/cache failure
  pattern as cross-repository CI debugging context.
- **2026-07-30:** Added the local PythTB tight-binding app prototype notes,
  corrected the widgets-base NumPy/Bokeh state against the post-`v3.0.0a3`
  checkout, and recorded current NumPy 2/PythTB validation.
