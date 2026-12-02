# CP2K Unfolding and Sparse Overlap

- **Status:** Current CP2K hBN workflow and projections qualified functionally on the finite path; official releases and broader scientific/ALPS coverage remain distinct.
- **Last updated:** 2026-12-02
- **Campaign verification:** 2026-11-14 for the current source/PR/release inventory and recorded November11–14 acceptance. Historical native/GUI evidence keeps its own source fingerprint; this memory update runs no scientific acceptance.
- **Current verification:** 2026-11-04 for the scoped source/PR/release continuation below; numerical and browser evidence retain their own dated source and limits.
- **October 31 verification:** read-only release/PR/branch inspection and current continuation plan; no new runtime installation, numerical tests or deployment.
- **October 14 verification:** geometry/core/CLI/frontends merged, Surfaces #284 and ALPS #11 refreshed/green or locally validated, and exact current preview pins. October 13 native graphene validation retains its exact assembled source.
- **Last verified:** 2026-10-14 for current PR/release/preview state; 2026-10-12 for the #199 merge, tools #24 review gate and backend #228 CI; October 11 audit checked all four tools PRs. September 26 numerical results and older real CP2K/Daint tests retain their original dates.
- **Related topics:** [platform](aiida-aiidalab-platform.md), [CP2K SPM](cp2k-spm-skew-cells.md), [spin systems](spin-polarized-systems.md)

## December 2: archived hBN results in the released viewer

[Surfaces 2.0.0](https://github.com/nanotech-empa/aiidalab-empa-surfaces/releases/tag/v2.0.0)
includes the correction that invalidates the two unfolding previews when
primitive vectors change, and the download of the archived unfolding arrays.
On the hBN browser fixture, restoring the original input restored both
previews; the two downloads matched the stored NPZs, including all 46 arrays.
These checks cover UI state and preservation of stored results. They do not
extend the scientific convergence claims of the November 14 test.
[Preview change](https://github.com/nanotech-empa/aiidalab-empa-surfaces/pull/372) ·
[Archive downloads](https://github.com/nanotech-empa/aiidalab-empa-surfaces/pull/373).

## November 14: maintained Surfaces hBN unfolding acceptance

The current SPM source is `a0e486a12ad0102c6af5f9a9572c2449ec26e81e`, shared
backend `43577b4b0bafdd449352685311c785420f2e3a39`; the current app source is
listed in the platform closure. Older draft/preview queue entries below retain
their dates and do not imply that those PRs still need merging.

S09 actual GUI prepared a72atom hBN 6 × 6 primitive model: detS=36, 36 folded
samples and 7 on-path points. Independent basis/atom mapping and reciprocal K/M
checks passed, with mapping displacement below 5e-13 Å. Automatic primitive
selection and explicit path review remain separate controls.

ARM-native admission found the SCF form hardcoded ELPA/AVX 2 even though the
backend already supported a choice. Focused
[Surfaces 354](https://github.com/nanotech-empa/aiidalab-empa-surfaces/pull/354)
exposes that existing option; it does not change the physical algorithm or
install a different binary. The user-reviewed form then submitted exactly one
workflow `835173c9-bb8c-4e5f-a562-150e2e60f0e0`, with three serial native stages:
OT8MPI ×1 thread, diagonalization 8MPI ×1 thread, helper 1 CPU. All finished 0, no retry.
Forty-one scoped native checks and actual projection/window/k-map/fresh-reopen
GUI checks passed. Completed pages and passive sampler were closed.

This finite functional case computed only 8 empty **supercell** MOs on a7point
path. It is not a dense conduction-band dispersion, full-BZ sum-rule check or
cross-code energy-convergence study. GUI NPZ/plot downloads were not claimed
where the actual page did not provide them. No CP2K repetition was used as a
substitute for the separately agreed full-path QE/BandUPpy B05 case; see
[the QE topic](qe-banduppy-unfolding.md#november-1314-complete-current-guinative-route-and-final-hbn-overlay).

Sparse overlap/basis validation and newer lifecycle code were preserved during
current-base ports. Do not restore old whole files from preview branches or
silently assume a path request creates extra native folded points. Official SPM/
backend/app releases containing the tested tree remain publication work, distinct
from this existing-container scientific/GUI evidence and future ALPS acceptance.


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

- **Completed/superseded:** #30 merged on 2026-07-30 as
  `af421672ee0992f9bcd45590ab2e1bef364d7bbf`; the September tools stack below
  supersedes the old local-only #24 adaptation blocker.
- #199 and tools #24/#32/#33/#34 are merged. Complete review/release of the
  refreshed backend #205/#228 and Surfaces #284; preserve optional-path handling. Update
  derived alpha assemblies and exact downstream pins only after reviewed
  component heads are selected and integrated tests pass.
- Finish the `aiida-nanotech-empa` and surfaces stacked PR review in dependency
  order.
- The standalone viewer/form fix in Surfaces #284 is implemented and tested;
  complete human/browser acceptance and review rather than treating it as unpatched.
- Release the production package and replace ad-hoc Daint wrappers with released
  entry points.
- Replace the temporary Daint source ref `d4203fd` only after a release
  containing the PR #24 CLI has been identified and tested.
- Update `aiidalab-empa-setup` and `aiidalab-alps-files` when production codes
  are finalized.

## September 26 general-path fixes from “Review aiidalab PR 537”

The user authorized the scientific geometry correction after the default-path
problem was identified. The folded k-grid and sparse unfolding-weight engine
were **already general**, not hexagonal-only. The defects were hardcoded
G-K-M-G defaults in the AiiDA/CLI paths and incomplete/incorrect special-point
tables: a 60/120-degree hexagonal K mismatch, oblique cells treated as
rectangular, and missing centered-rectangular handling.

The maintained split stack, verified open/non-draft on September 26:

| PR / owner | Head branch -> base | Published head |
| --- | --- | --- |
| [nanotech-empa/cp2k-spm-tools#24](https://github.com/nanotech-empa/cp2k-spm-tools/pull/24), geometry | `feature/cp2k-sparse-unfolding-cli` -> `main` | `4a505e477bb132344ca1338be7033c087e0fc0e9` |
| [nanotech-empa/cp2k-spm-tools#32](https://github.com/nanotech-empa/cp2k-spm-tools/pull/32), core | `feature/cp2k-unfolding-core` -> `feature/cp2k-sparse-unfolding-cli` | `c29c27b7e79f4662e3ed565e4a07a311206f1913` |
| [nanotech-empa/cp2k-spm-tools#33](https://github.com/nanotech-empa/cp2k-spm-tools/pull/33), CLI | `feature/cp2k-unfolding-cli` -> `feature/cp2k-unfolding-core` | `4adb5bead0d030f4ed440bd3e6e9df683d25bb22` |
| [nanotech-empa/cp2k-spm-tools#34](https://github.com/nanotech-empa/cp2k-spm-tools/pull/34), frontends | `feature/cp2k-unfolding-frontends` -> `feature/cp2k-unfolding-cli` | `cd97fc02f49c172b21811e5da5389368d6ce5415` |
| [nanotech-empa/aiida-nanotech-empa#199](https://github.com/nanotech-empa/aiida-nanotech-empa/pull/199), SCF/unfolding contract | `split/pr-a4-scf-unfolding` -> `master` | `1277fc03c32ec56c5992c779c639d4cecac053b9` |

Implementation now covers all five 2D Bravais families and 1D, including swapped,
skewed and non-reduced bases. Reciprocal Bragg-plane construction after basis
reduction retains the integer transformation back to the supplied primitive
basis. Explicit user paths remain authoritative; omitted/empty paths select
automatic defaults. Multi-character labels such as A1/H1 are supported and a
closed path retains its final Gamma point. One-sided or invalid energy windows
are rejected because the underlying reader silently ignored one-sided bounds;
unused `--tol` was removed rather than given arbitrary physical semantics.

Path selection still uses only points folding to the supercell Gamma point. A
different path does not manufacture unsampled k-points or guarantee sampling of
every special point. With fixed WFN/overlap/mapping, it selects from the same
full-grid weights rather than changing them.

### Independent scientific validation and ASE counterexample

The other chat reported **59 geometry tests**, **90 CLI tests**, **92 complete
tools-stack tests**, and **50 focused AiiDA tests with core 2.9.2**. Analytic
Bloch states passed serial and real two-rank MPI checks for 1D/all five 2D
families, maximum weight error below `1.2e-15`. Independent Bragg-plane tests
check special points. These counts overlap and must not be added. **No new
CP2K SCF or Daint run was performed for this change.**

ASE was already available, but its 3.29.0 oblique mapping failed an independent
geometry check; the fix uses direct construction without dependency changes.
The [public minimal reproduction](https://github.com/nanotech-empa/cp2k-spm-tools/pull/24#issuecomment-5848473078)
used Python 3.12.11, NumPy 2.5.2 and:

```python
Cell([[1, 0, 0], [-0.4, 1.3, 0], [0, 0, 0]]).bandpath(npoints=0)
```

The supplied 2D metric was `[[1, -0.4], [-0.4, 1.85]]`, but the returned path
cell metric was `[[1.85, -0.4], [-0.4, 1]]`. Returned H was approximately
`[0.67159763, -0.42899408, 0]`; in the supplied reciprocal basis,
`k·G - |G|²/2 = 4.817138242750104` for reciprocal index `[1, -1]`, outside the
first Brillouin zone. Its nearest reciprocal image was strictly inside the zone,
not a vertex: this was not cured by choosing an equivalent representative.
No upstream ASE issue was filed; that remains a user/maintainer decision.

### Publication and remaining gates

Sasha was notified after the push in
[nanotech-empa/aiida-nanotech-empa#199](https://github.com/nanotech-empa/aiida-nanotech-empa/pull/199#issuecomment-5848605261).
At the documentation-import check, unit jobs for Python 3.11/3.12/3.13,
pre-commit and patch coverage passed; examples were still running and
`codecov/project` failed in
[run 36260826097](https://github.com/nanotech-empa/aiida-nanotech-empa/actions/runs/36260826097).
Do not call this all-green or mistake publication for merge/deployment. The
Python 3.11 entry is existing CI evidence, not an exception newly authorized by
the modern support policy. No alpha release tag, source pin, local code wrapper
or Daint deployment was changed by these pushes. Preserve the earlier real-run
evidence below as historical validation of its exact revisions.

## October 11/12 release audit

**Historical snapshot:** the open-tools/review and #228 CI-installation gates
below are superseded by the October 14 state and validation record.

The September 26 pending-#199 gate above is superseded: backend
[#199](https://github.com/nanotech-empa/aiida-nanotech-empa/pull/199) merged
September 28 as `31838e8d773bcfbc661699be5985715119c3c5ab` with green final
checks. The canonical tools sequence #24 -> #32 -> #33 -> #34 remains open,
mergeable and has green checks. #24 still has CHANGES_REQUESTED: its requested
split is reflected in the four-part stack, but the reviewer decision must be
resolved rather than treating green CI as approval. No new Daint/SCF numerical
validation was performed by this audit.

Backend [#228](https://github.com/nanotech-empa/aiida-nanotech-empa/pull/228),
`split/pr-a4b-unfolding-pdos-projections` -> `master`, remains open at
`6c422e5188ce447a2bd53435eb49ece3baca5938`. It prints per-atom PDOS with
unfolding, retrieves/validates `unfolding_projections.npz` and rejects conflicting
user PDOS lists. Python 3.11/3.13 and pre-commit pass; Python 3.12 fails before
tests while resolving `aiida-core>=2.8,<3`, and examples are skipped. This is
not an all-green PR; the audit did not identify the resolution failure's cause.
Review interactions with #205's MPI metadata and the tools CLI before merging.

The [platform audit](aiida-aiidalab-platform.md#surface-release-and-component-cleanup-audit-2026-10-1112)
records the proposed cleanup/release sequence. Preserve the maintained tools
and backend PRs as implementation owners; refresh the derived preview and
wrappers only after those heads move. No merge or release was executed here.

## October 14 merged tools and form contract

Tools geometry #24, sparse core #32, serial/MPI CLI #33 and plotting/widgets
#34 merged into main October 14, with the skewed-STM #21 merge recorded in
[SPM](cp2k-spm-skew-cells.md#october-14-spm-merges-threshold-guard-and-memory-follow-up).
The old requested-split/open-stack state is superseded. Latest release v1.6.0
predates the bundle; the current app preview source is threshold PR #36 at
`09139b5c674275fd240e3c4541f275575e784891`, which contains all five merges.

The user approved reading the **correct physical CP2K cell**: supported length
units are converted to Ångström, and ABC plus angles is constructed into the
actual vectors. Unsupported forms are rejected explicitly. No orthogonal
substitute is used for an oblique input. Canonical IO/geometry changes belong
to the SPM components, not an assembly-only patch.

The October 13 native reference used SPM assembly
`9a34a25263684757a24ee4143145bef94e478d3b` and CP2K 2023.1 PBE/
DZVP-MOLOPT-GTH/GTH-PBE, 600 Ry (relative cutoff 60 Ry), `EPS_SCF 1e-8`.
A graphene 2-by-1 Gamma supercell was unfolded against independently computed
primitive Gamma/M states. Eighteen bands agreed within **4.55e-5 eV**
(0.0455 meV); maximum wrong-k-point weight was **5.24e-10**, and normalization
error **3.27e-14**. Serial/two-rank MPI unfolding agreed within **2e-12**.
Fresh Bohr and ABC/angle equivalent-input SCFs gave energy changes at most
**2.08e-6 eV**, weight changes **3.01e-11**. These are independent physical/
input-representation checks, not only same-code unit tests.

The user also approved aligning Surfaces with merged backend #199:
current primitive-basis handling, serial post-processing and lattice-dependent
default paths when the path field is empty. Explicit paths remain available.
Potentially expensive automatic basis detection **must not run silently**:
provided atom indices are used directly; with empty atom input, the user must
press **Check primitive cell** to detect them before proceeding. The form
tooltip/wiring and source checks confirm this contract. Overlap threshold uses
`BoundedFloatText(min=0.0)`; the backend/library/CLI negative-input error is
recorded with SPM #36.

Surfaces [#284](https://github.com/nanotech-empa/aiidalab-empa-surfaces/pull/284)
is open/green at `bb92c6fb52565fca8afdefcca065400a9acf774c`; its
`unfolding-preview` extra selects the same backend/SPM source as the maintained
stack. #283 supplies the SCF builder regression and `scf-preview` CI extra.
An actual Surfaces form -> backend SCF -> serial sparse conversion/unfolding
-> viewer path completed locally with explicit basis indices and independent
SQLite storage. This was not a browser/daemon/ALPS-queue acceptance test.
The current backend #205/#228 checks are green; the October 11 dependency
installation failure is superseded, while human review remains.

ALPS [#11](https://github.com/nanotech-empa/aiidalab-alps-files/pull/11) is
open/ready at `4ecd0fb47ca39679735c71237f7090d5ccdb79c3`, selecting immutable
SPM source `09139b5...` under interim `surfaces-v2-09139b5` names. YAML/Bash
and all four CLI `--help` checks passed locally; the existing assembly carries
it at `3307c9e21053f82d2b3b09a0df74cdec26eebfa8`. The code registrations/
wrappers were not deployed to ALPS. Earlier Daint CLI/cell-unit smoke checks
used `7ca25c980cf25dc4237b22fd7703023fcb11e87a`, not the later #36 head; they
were not a full app submission. Do not relabel that old smoke evidence as
current-wrapper deployment or a new numerical benchmark.

Remaining: review #36 and the connected backend/Surfaces components, publish
and test the new official SPM release/uenv, replace temporary source refs in
the existing canonical release route, then perform actual browser/ALPS app
acceptance. Preserve explicit basis/MPI/path contracts and old immutable
alpha tags. The [platform record](aiida-aiidalab-platform.md#october-14-empa-merge-preparation-and-legacy-versions)
owns exact common dependency pins, legacy releases and the complete merge plan.

## October 27 pause and next component

Backend #204 and its SPM-tools #41 companion are merged; see the
[platform handoff](aiida-aiidalab-platform.md#october-27-backend-merges-and-paused-handoff).
The next candidate is backend #205 (flexible DFT settings/MPI unfolding), which
still requires review against updated master and verification of parent-test
propagation. The user paused further work so Sasha can work, with continuation
planned for Monday, 2 November 2026. Do not refresh components, change pins,
submit calculations or resume merges automatically during this pause. The long
scientific suite is deferred to the combined stack.

## October 31 next review after the pause

The next step is to review Sasha's extracted PBE0 branch before reducing and
refreshing #205. See the [PBE0 source comparison](cp2k-spm-skew-cells.md#october-31-pbe0-extraction-and-parser-follow-up)
and [release handoff](aiida-aiidalab-platform.md#october-31-dependency-refresh-and-monday-handoff).
#205 remains at `7d6e6be78f657590e28490f76e4a27d592acdf07`; its October 27 CI
has two failed filename-quoting assertions (`"t_c_g.dat"` versus `t_c_g.dat`),
with 228 other unit cases passing on Python 3.12. Its post-processing helper
still assumes the first configured basis file is primary, so recheck it against
the multi-file contract from merged #204/SPM #41.

#207 remains at `7a1127d149cbf7d7f3bb998a32e6818e6eebb753`, is retargeted to
master after #206 merged, conflicts and includes old parent changes in a
23-file diff. Refresh it to the intended focused Lowdin output change while
preserving current defaults/tests. Do not treat historical green checks as
validation against today's master. No code, pins or processes were changed;
work remains paused until the planned November 2 continuation, and the long
scientific suite is deferred until the stack is combined.

## November 4: merged workflow and explicit preparation

The October pause/conflict lists are historical. Backend #205/#207/#228 and
Surfaces #284–#287 are merged. #205 requires explicit primitive-basis atom
indices before submitting the SCF/unfolding workflow. The form may compute a
suggestion only when the atoms field is empty and the user presses **Check
primitive cell**; expensive basis discovery must not run silently on loading.
Serial post-processing remains the default; explicit Code/options MPI policy
controls the launcher, not simply requesting more CPU cores. Empty band paths
use the validated lattice-dependent backend default rather than forcing G-K-M-G.

SPM #41/#42 and backend #204/#205 now carry ordered multi-file orbital bases
through overlap, STM, HRSTM and orbital-image requests. An ADMM file appearing
first is not mistaken for the orbital basis. Quoted Coulomb-data filenames and
optional SCF overrides remain supported after Sasha's PBE0 extraction #234.
The relevant later unit evidence is 287 backend tests for #205 and 211 SPM
checks for #42; these do not replace the deferred combined scientific suite.

Shared DFT cell preparation is now explicit and reversible through backend
#236 / Surfaces #330, with backend guards instead of silent resizing. It is
independent of the unfolding algorithm and of dedicated GW methods. Current
release/deployment boundaries and held ELN consumers are in the
[November platform handoff](aiida-aiidalab-platform.md#november-4-empa-merge-and-release-continuation).
Official SPM v1.6.0 still predates the feature bundle; no new unfolding
scientific calculation or ALPS acceptance was performed by this memory update.

## Update History

- 2026-12-02 — [Archived hBN results in the released viewer](#december-2-archived-hbn-results-in-the-released-viewer).

- **2026-11-14:** Current CP2K hBN workflow and projections qualified functionally on the finite path; official releases and broader scientific/ALPS coverage remain distinct. Earlier dated science retains its original source identity; no test was rerun by this memory update.

- **2026-11-04:** Imported the unpublished October continuation, then superseded its pending state with merged explicit-basis/MPI/multi-file/form contracts; retained separate numerical and deployment gates.

- **2026-10-31:** Recorded the PBE0-first review sequence, exact #205 unit failures/basis routing concern and #207 conflicts; kept the Monday pause and combined-suite deferral.

- **2026-10-27:** Cross-linked the paused handoff and the still-unreviewed #205 continuation; no new unfolding validation or deployment.

- **2026-10-14:** Superseded the open tools and #228 CI-failure gates with
  verified merges/green heads; imported physical graphene/equivalent-cell
  validation, explicit basis-detection and corrected form/viewer contracts,
  current ALPS source identifiers and separate local/Daint/deployment scopes.

- **2026-10-12:** Superseded #199's old pending-review status with its verified
  merge; recorded green tools checks with #24's remaining review decision and
  #228's PDOS interface/dependency-installation CI failure. No numerical rerun.

- **2026-09-26:** Imported the other review chat's completed general-path
  correction, maintained four-PR tools stack plus #199, independent reciprocal
  geometry/Bloch-state validation, ASE counterexample and outstanding
  CI/review/deployment gates. Corrected the long-stale #30 merge blocker.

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
