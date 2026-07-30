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

[`aiidalab-widgets-base#751`](https://github.com/aiidalab/aiidalab-widgets-base/pull/751)
removed the obsolete `requests_cache.disabled()` wrapper from ELN connections,
removed the corresponding extra dependency, and raised the AiiDAlab floor. It
was tested in the real Python 3.12/AiiDA 2.8/ipywidgets 8 instance with openBIS
and merged on 2026-05-22.

[`aiidalab-widgets-base#734`](https://github.com/aiidalab/aiidalab-widgets-base/pull/734)
removed `BandsDataViewer` and the `bokeh` dependency. The PR was verified on
2026-07-30 as merged on 2026-06-11. This is the small but important
NumPy-2-era compatibility point remembered from earlier QE-related discussions:
the fix was not a scientific QE workflow change, but removal of the obsolete
Bokeh-based viewer/dependency path from widgets-base.

### QE app compatibility work

[`aiidalab-qe#1512`](https://github.com/aiidalab/aiidalab-qe/pull/1512)
remains open as of 2026-07-30. The original branch combined too many unrelated
Python 3.12/AiiDA 2.8 changes. Resume by reading Daniel's review comments and
splitting the work into focused PRs; do not continue adding to the combined PR.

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

## Open Follow-Ups

- Fix the standalone CP2K unfolding viewer in surfaces PR #284.
- Continue splitting `aiidalab-qe#1512` according to review feedback.
- Revisit `aiidalab-home#156` only if personal Docker-image testing is still
  needed.
- Before merging any stacked EMPA series, verify every intermediate PR against
  its declared base and then verify the complete stack.

## Update History

- **2026-07-30:** Initial import from the long-running AiiDA/AiiDAlab development
  chat; current runtime and mutable PR states were re-checked.
- **2026-07-30:** Added widgets-base #734 as the remembered NumPy 2/Bokeh
  compatibility fix and generalized the ipywidgets 8 accordion failure pattern.
