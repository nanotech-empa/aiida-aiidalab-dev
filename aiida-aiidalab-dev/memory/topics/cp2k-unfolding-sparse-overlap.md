# CP2K Unfolding and Sparse Overlap

- **Status:** Sparse overlap CLI merged; unfolding migration and workflow stack remain under review
- **Last updated:** 2026-08-17
- **Last verified:** 2026-08-17
- **Related topics:** [platform](aiida-aiidalab-platform.md), [CP2K SPM](cp2k-spm-skew-cells.md), [spin systems](spin-polarized-systems.md)

## Repository Ownership

- Overlap parsing and reusable unfolding implementation:
  [`cp2k-spm-tools`](https://github.com/nanotech-empa/cp2k-spm-tools)
- AiiDA overlap/unfolding CalcJobs and SCF orchestration:
  [`aiida-nanotech-empa`](https://github.com/nanotech-empa/aiida-nanotech-empa)
- Submission and viewer notebooks:
  [`aiidalab-empa-surfaces`](https://github.com/nanotech-empa/aiidalab-empa-surfaces)
- Historical prototype consumer:
  [`useful-notebooks`](https://github.com/nanotech-empa/useful-notebooks)

Reusable production logic must live in `cp2k-spm-tools`, not in
`useful-notebooks`. AiiDA plugins orchestrate codes and provenance; notebooks
submit and visualize only.

## Sparse Overlap Matrix Decisions

[`cp2k-spm-tools#23`](https://github.com/nanotech-empa/cp2k-spm-tools/pull/23)
added the sparse overlap NPZ CLI and merged on 2026-07-29, closing
[issue #22](https://github.com/nanotech-empa/cp2k-spm-tools/issues/22).
[`useful-notebooks#5`](https://github.com/nanotech-empa/useful-notebooks/pull/5)
was merged as the dependent consumer migration.
[`useful-notebooks#6`](https://github.com/nanotech-empa/useful-notebooks/pull/6)
separately raised that repository's floor to Python 3.12 and merged on
2026-07-24. Keeping these as separate PRs prevented the runtime-policy change
from obscuring the unfolding migration.

The parsed AO extent comes from CP2K row labels and column headers and is
independent of threshold. Threshold changes stored entries, never matrix shape.
An explicit atomic-orbital count therefore has these semantics:

- Equal to the parsed extent: no-op.
- Greater than the parsed extent: valid zero padding because the log may contain
  only a subset of a larger basis.
- Smaller than the parsed extent: contradiction and must raise an explicit
  `ValueError`; it is not implicit cropping.

Cropping would require a separate interface with defined metadata behavior.
Warnings for gaps in parsed AO indices were added by merged PR #29.

## Consolidated Overlap API

[`cp2k-spm-tools#30`](https://github.com/nanotech-empa/cp2k-spm-tools/pull/30)
consolidates overlap I/O onto one `Cp2kOverlapMatrix` dataclass with:

- `from_cp2k_output()`
- `from_npz()`
- `to_npz()`

The threshold is now a field and round-trips through NPZ. Parser mathematics is
unchanged. The PR was approved after real workflow validation; GitHub pytest and
pre-commit checks were green on 2026-07-30.

Downstream unfolding code must migrate to these methods and preserve threshold
when packing/unpacking overlap data for MPI.

## Unfolding Architecture

Draft [`cp2k-spm-tools#24`](https://github.com/nanotech-empa/cp2k-spm-tools/pull/24)
moves geometry, k-path, PDOS, plotting, serial CLI, and MPI CLI code from
`useful-notebooks` into the production package.

The non-orthogonal localized-basis weight uses the sparse overlap metric. The
mapping must identify primitive-cell AO indices and supercell replicas. The
workflow retrieves band weights, mapping diagnostics, atom/orbital projections,
and all data required for plotting.

AiiDA orchestration is split across the `aiida-nanotech-empa` PR stack:

- [`#196`](https://github.com/nanotech-empa/aiida-nanotech-empa/pull/196):
  CP2K SCF overlap foundation.
- [`#199`](https://github.com/nanotech-empa/aiida-nanotech-empa/pull/199):
  SCF unfolding post-processing.
- [`#205`](https://github.com/nanotech-empa/aiida-nanotech-empa/pull/205):
  flexible DFT settings and MPI unfolding.

The connected app work is in surfaces
[`#284`](https://github.com/nanotech-empa/aiidalab-empa-surfaces/pull/284)
and projection viewer [`#285`](https://github.com/nanotech-empa/aiidalab-empa-surfaces/pull/285).

## Historical Useful-Notebooks Prototype PR

Before the production migration, a local prototype in `/home/jovyan/UNFOLDING`
was reorganized from the sparse notebook `cp2k_unfolding_clean_v7_sparse.ipynb`
into reusable modules and a thin notebook frontend. The local refactor created
modules for CP2K WFN/overlap I/O, geometry and AO mapping, sparse unfolding,
k-path handling, widgets, and plotting. The notebook diagnostic for MO
normalization was changed to use sparse algebra instead of converting the full
overlap matrix with `S.toarray()`.

That prototype was pushed to
[`useful-notebooks`](https://github.com/nanotech-empa/useful-notebooks) on
branch `cp2k-band-unfolding-prototype` as commit
`568bdc10af0f8535dc93f4c03b315a28bb5170b2`
(`Add CP2K band unfolding prototype`) and opened as draft
[`useful-notebooks#4`](https://github.com/nanotech-empa/useful-notebooks/pull/4).
As verified on 2026-07-30, PR #4 is closed, still marked draft, and was not
merged. It should be treated as historical prototype context, not as the current
consumer path. The later
[`useful-notebooks#5`](https://github.com/nanotech-empa/useful-notebooks/pull/5)
was verified on 2026-07-30 as merged on 2026-07-24 and is the durable consumer
migration toward `cp2k-spm-tools`.

Prototype validation from the original AiiDAlab Docker session used
`/home/jovyan/small-UNFOLDING`: `cp2k-spm-tools` loaded 7 selected MOs with
coefficient shape `(7, 528)`; the overlap parser returned shape `(528, 528)`
with 278784 stored entries; geometry mapping found `nrep = 12` and
`nao_prim = 44`; the sparse unfolding path produced weights with shape
`(12, 7)`. Those checks validated notebook/module wiring and sparse code paths,
but they were not a replacement for the later production-package validation.

## Decisive PR #30 Validation

A local integration combined PR #30 with the unique unfolding commits from PR
#24 and adapted only the API calls. The integration commit was
`c5d3bcf` (`Adapt unfolding to consolidated overlap API`); this was a local
validation branch, not a published replacement for PR #24.

Tests before the real run:

- PR #30 alone: 12 tests passed; pre-commit passed.
- PR #30 plus PR #24 integration: 18 tests passed; pre-commit passed.
- MPI overlap pack/unpack retained shape, nonzero count, and threshold on a real
  CH4 overlap fixture.

A full spin-polarized PBE CP2K SCF and unfolding workflow was then rerun on
Daint for a 287-atom system with 5027 AOs and an approximately 809 MB overlap
log. The PR #30 integration and the current reference CLI were run against the
same CP2K WFN and overlap data:

- All 40 arrays in `unfolding_bands.npz` were bit-for-bit identical.
- All 18 arrays in `unfolding_projections.npz` were bit-for-bit identical.
- Both stderr files were empty.

Useful AiiDA UUIDs in the development profile:

- Full rerun WorkChain: `23ae287f-bc73-41bf-8f94-955b364d40a1`.
- PR #30 integration unfolding CalcJob: `83b1491a-06ed-4120-b681-59c1a6527d30`.
- Same-WFN reference CalcJob: `c01f7f42-1386-4511-875a-8cc1320997b7`.

These UUIDs locate local provenance but are not substitutes for reproducible
repository tests.

## Historical All-Unit Weight Bug

An older production workflow (`UUID 1e8131cd-353d-4495-b476-6b5e175aca3b`)
reported:

- `nao_super = 5027`
- `nao_prim = 5027`
- `nrep = 144`

The primitive basis had incorrectly become the entire supercell basis. Every
state consequently received spectral weight approximately 1 at every k-point.
The corrected mapping used `nao_prim = 79` and produced nontrivial k-dependent
weights. Comparing the historical and corrected files gave maximum pointwise
weight differences near 0.99995; this was correction of the old mapping, not a
numerical regression from PR #30.

Do not use the historical all-unit output as a scientific reference. Eigenvalue
agreement alone cannot validate unfolding weights.

## Configured Development Codes

As of 2026-07-30 the profile included labels for the released, PR #24, and PR
#30 integration unfolding wrappers on Daint. These are mutable development
codes; inspect `verdi code show` and the remote wrapper before reuse. In
particular, the PR #30 integration wrapper is a test artifact and should not
become the production setup by accident.

[`aiidalab-alps-files#7`](https://github.com/nanotech-empa/aiidalab-alps-files/pull/7)
merged on 2026-07-24 as commit
`f248822fe8e45851b7dc66e3050242638de2d266`. It registers the
`nanotech_empa.cp2k_unfolding` code on Daint through
`cp2k-unfold-wfn-sparse-mpi`. The `cp2k-spm-tools/1.5.0` uenv supplied the
Python/MPI runtime but did not yet contain the unfolding CLI, so the setup
installed exact source commit `d4203fd`. This source override is intentional,
reproducible, and temporary until the first released package containing PR #24
is available. Validation included `mpi4py` 4.0.1 in the target uenv, 6/6 Daint
computer tests, and an AiiDA code smoke test.

Do not silently replace that exact ref with a branch or Git HEAD. After the
production release, replace the source override with the released entry point
and revalidate the wrapper and code registration.

## Surfaces 2.0.0a0 Preview Deployment

The nonofficial Surfaces alpha integrates the later CP2K SPM/unfolding work at
exact `cp2k-spm-tools` commit
`8bb2a13fd73af12c7ee5ec1eb688a3b07ed89276`. Its ALPS configuration is commit
`fadab8cb92fe947b0fd8aa473cb5aaf909073983` on branch
`integration/surfaces-v2.0.0a0`. It creates isolated preview codes rather than
reusing or overwriting the production PR #24 setup:

- `overlap-surfaces-v2.0.0a0-8bb2a13`
- `cp2k-unfolding-surfaces-v2.0.0a0-8bb2a13`

The remote checkout is detached at the exact source commit under
`/users/<cscsuser>/src/cp2k-spm-tools-surfaces-v2.0.0a0`, and the wrapper names
also carry the preview suffix. The setup app commit
`581d66dab1b77f3986248fd8af4a2e099e11c6a3` defaults to that ALPS branch, but
the UI selects a moving branch, not an immutable commit. Before setup, require
the displayed config revision to begin `fadab8cb92fe`; stop if it has moved.

This preview is an integration vehicle while the normal unfolding PRs remain
under review. It must not become the production setup accidentally, and its
existence does not remove the need to finish the focused PRs, releases, and
production wrapper migration described above.

## Recovered Daint Sparse-Overlap Setup

A read-only SSH audit on 2026-08-17 verified access to
`daint.alps.cscs.ch` as user `cpi`, the expected Slurm/uenv commands, and
the personal uenv images used by the preview. `uenv image find` returned no
global match for several private images, but `uenv image ls` confirmed
`cp2k-spm-tools/1.5.0:1658742098`, `ppafm/0.4.0:1829383183`, and
`cubehandler/0.1.0:1771514270` in the user's repository. Do not treat a
global-find miss as proof that a user-local image is unavailable.

The Daint account already contained
`/users/cpi/bin/cp2k-overlap-to-sparse-npz-surfaces-v2-preview`, byte-for-byte
matching the recovered wrapper, and the remote preview checkout was detached at
`8bb2a13fd73af12c7ee5ec1eb688a3b07ed89276`. However, surviving ALPS commit
`fadab8c` neither copied that wrapper nor declared a
`nanotech_empa.sparse_overlap` code. The local
`integration/surfaces-v2.0.0a0` checkout was therefore patched to:

- copy and make the sparse wrapper executable;
- register
  `sparse-overlap-surfaces-v2.0.0a0-8bb2a13@daint.alps_<grant>`;
- use `cp2k-spm-tools/1.5.0:1658742098`, the default view,
  `OMP_NUM_THREADS=1`, and serial sparse conversion.

A rendered setup for user `cpi` and grant `lp83` produced the expected
wrapper path and label. Running the wrapper with `--help` inside the intended
uenv succeeded. The remote CP2K data directory contained `dftd3.dat`.
The recovered configuration was confirmed to be present in ALPS files PR #9
and squash-merged into `integration/surfaces-v2.0.0a0` on 2026-08-17 as
`3ef32074be647ac72393d0ffd26022a64e600d7f`. It is no longer dependent on the
reconstructed Docker container, but remains preview integration rather than a
released production configuration.

Local unfolding differs from sparse conversion: the reconstructed SCF workflow
sets unfolding `withmpi` when `nproc > 1`. Register its MPI-capable
`cp2k-unfold-wfn-sparse-mpi` executable without forcing `--no-with-mpi`.
Sparse overlap, Bader, PPAFM, and cubehandler remain serial.

## Open Follow-Ups

- Merge PR #30, then rebase/adapt PR #24 to the consolidated API and rerun serial
  and MPI tests.
- Publish the PR #24 adaptation rather than relying on local commit `c5d3bcf`.
- Finish the `aiida-nanotech-empa` and surfaces stacked PR review in dependency
  order.
- Fix the standalone viewer regression in surfaces PR #284.
- Release the production package and replace ad-hoc Daint wrappers with released
  entry points.
- Replace the temporary Daint source ref `d4203fd` only after a release
  containing the PR #24 CLI has been identified and tested.
- Update `aiidalab-empa-setup` and `aiidalab-alps-files` when production codes
  are finalized.

## Update History

- **2026-08-17:** Recorded the merged ALPS recovery configuration and removed the obsolete local-only warning.

- **2026-08-17:** Recovered the missing Daint sparse-overlap wrapper/code configuration, verified user-local uenvs and CP2K data, and corrected localhost unfolding MPI registration.

- **2026-08-14:** Recorded the exact, isolated overlap/unfolding deployment used
  by the Surfaces `v2.0.0a0` preview and the mandatory ALPS branch-head check.

- **2026-07-30:** Initial import; PR states and the final same-WFN comparison
  were verified.
- **2026-07-30:** Added historical context for the closed useful-notebooks
  prototype PR #4 and distinguished it from the merged #5 consumer migration.
- **2026-07-30:** Recorded the merged Python-3.12 policy split and the
  deliberately exact, temporary Daint source pin used before a production
  unfolding CLI release.
