# CP2K SPM Tools and Skewed Cells

- **Status:** Modern Surfaces/NEB/PDOS/shared cube and Nano original-cube/LDOS corrections merged and scoped actual GUI/native checks completed; scientific and timing limits retained.
- **Last updated:** 2026-12-02
- **Campaign verification:** 2026-11-14 for the current source/PR/release inventory and recorded November11–14 acceptance. Historical native/GUI evidence keeps its own source fingerprint; this memory update runs no scientific acceptance.
- **Current verification:** 2026-11-04 for the scoped source/PR/release continuation below; numerical and browser evidence retain their own dated source and limits.
- **October 31 verification:** read-only release/PR/branch inspection and current continuation plan; no new runtime installation, numerical tests or deployment.
- **October 14 verification:** five SPM feature PRs merged, threshold #36/issue #31 and memory issue #10 still open, latest published SPM v1.6.0, and the corrected aiida-cp2k #230/#231/#234 heads/CI. Numerical validation below retains its October 13 source and limits.
- **Last verified:** 2026-10-14 for current PR/release/preview state and the gap-parser correction; 2026-10-11/12 for CP2K #230/#231/#232 and the skewed-tools/viewer PR state; mathematical and real-run evidence below retains its original dates.
- **Related topics:** [platform](aiida-aiidalab-platform.md), [CP2K unfolding](cp2k-unfolding-sparse-overlap.md), [spin systems](spin-polarized-systems.md)

## December 2: saved camera and original render

In the [saved-view correction](https://github.com/nanotech-empa/aiidalab-empa-surfaces/pull/371),
the selected charge-difference volume reopened with its saved camera. The
full-grid rendering used the original 180³ grid; the 800 × 800 GUI PNG
matched the native output byte for byte without a new CP2K calculation. The
fixture distinguishes a real camera edit from display precision on restore.
The November release published [SPM tools 1.6.1](https://github.com/nanotech-empa/cp2k-spm-tools/releases/tag/v1.6.1)
and the [Surfaces consumer](https://github.com/nanotech-empa/aiidalab-empa-surfaces/releases/tag/v2.0.0).
This viewer acceptance did not retest skewed-cell extrapolation.

## November 24–27: STM/STS microscopy export

The Surfaces viewer exports stored values. Constant-isovalue STM maps represent
the constant-current analogue as a topographic height image. Constant-height
STM and STS maps retain their own signal and known simulation units. STS
point spectra use dI/dV versus the stored bias series. STM line profiles plot
height or signal along distance at the selected bias. No experimental current
calibration or artificial acquisition timestamps are inferred.

Default the SXM area to the smallest Cartesian rectangle enclosing the two
map cell vectors. For oblique grids, interpolate in the inverse lattice
basis and wrap only the physically periodic directions. Nonperiodic areas
outside the source grid have no calculated values. Keep the original arrays
and conversion metadata and check orientation with the actual consumer.
The user keeps the maps and optional curves in the viewer for export; an empty
selection yields the ordinary archive/provenance export. Subsequent exports to
the same simulation attach the new selected curves. See the
[openBIS integration](eln-openbis.md#november-2527-openbis-microscopy-demo-and-assistant).

## November 13–14: GUI/native acceptance, cube/render and restart corrections

**Current campaign source:** Surfaces
`e67f03840b10b318f95b5de90dfdb2a19001ac87`, backend
`43577b4b0bafdd449352685311c785420f2e3a39`, SPM
`a0e486a12ad0102c6af5f9a9572c2449ec26e81e`, shared widgets
`8a97ed1ab7b448217ec165df3a3ba48a7495e9dc`, cubehandler
`245db38e6a01279c3d911b4217fdf3757033ae14`. Earlier open-PR statements below
are dated history, not current merge instructions. See the platform closure for
current installation/hold decisions.

### Real structure/NEB and PDOS behavior

CH4 bare/slab and NH3 editor tests checked atom order, rigid placement, common
cell/PBC, immutable stored geometry and representation extras independently.
Visual supercells never became scientific geometry. Saved style fields survived
fresh reopen/node switching; explicit same-node Load can retain unsaved geometry/
style on official widgets-base 3.0.1, the known uninstalled #832 limitation.
Effective native XYZ/PERIODIC may differ from sourceFFF when preserving the
original 12 Å model; an unapplied NONE/MT suggestion is not the executed input.
Gold slab tests were editor-only, not native gold calculations.

NH3 geometry root `065c9d8a-479c-4561-b359-fd9cdde8c13d` and mirrored-endpoint
SCF `4b73d0c8-8597-48cf-901f-f743c6414f2f` were serial Standard/PBE-D3,
12 Å periodic, 4 MPI ×1 thread. The exact N reflection preserved H coordinates and
pair distances; the frozen 1 meV endpoint-energy comparison passed. Historical
NH3 NEB/restart/H2/adsorption evidence was reconciled before new submissions.

Surfaces #345 corrected a real contradiction: the rebuilt dropdown showed 1 while
the linked grouping model/helper still used 5. It restores reverse synchronization
and preserves valid divisors during rebuild; one model remains the source of
truth. Fifteen real GUI layouts (larger Daint layouts form-only) passed Show/tab
changes. Separate backend #244 fixes `int(NPROC_REP/tasks_per_node)` yielding zero
initial-SCF machines: allocate one complete replica environment with positive
integer factorization, preserving requested threads and parent options.
Surfaces #346 / QE postprocess #9 / Nano #97 refreshed all consuming pins. The CH4 native
regression passed actual 2MPI-SCF→4 MPI-BAND allocation and GUI results/export,
but BAND walltime / root exit 391 remained partial science, not a converged path.

Surfaces #348 removed nested output scrolling from canonical app pages and fresh
Search GUI. Surfaces #349 and the coordinated backend reader use repository APIs
for packed PDOS objects rather than assuming loose-file paths. The failure is
not evidence that users deleted files or that core lost the results. Fresh
44 atom benzene/hBN PDOS root `d1901e23-40a1-4a16-a604-6da042c25757` completed
serial OT/diagonalization at 4MPI ×1 thread; three-curve GUI, selections/Ylimits,
FWHM, PNG/SVG/CSV and fresh reopen passed. Preserve the intentional common
energy reference and existing projection semantics; no legacy array rewriting.

### Original-grid registration and shared rendering

Nanoribbons root `67881dcb-8301-4c3a-bc04-9faf45c6b666` completed 13 serial
native children 0 for C8H4/QE 7.5. Full original cubes exposed a real crop defect:
55.99999999999999 truncated to 55 while atoms used 56, shifting registration by
about 0.078125 Å. Backend #246 uses one integer crop origin consistently; focused
offline original-cube tests passed. Existing misregistered ArrayData remains
historical, not silently repaired. Nano #101 exposes supported original cube-file
viewing; corrected original 2D/3D/LDOS/download/reopen passed without repeating
SCF/bands. Nano #102 fixes Γ–X endpoint weights for 12 inclusive samples:1 at 0/11,
2 internally, preserving energies/Gaussians/cubes and k↔−k symmetry. An independent
full-BZ reconstruction and actual text/IGOR exports passed. The older Nano 3D
viewer remains explicit; a new shared CubeViewer port was not silently claimed.

The shared Surfaces/ORCA viewer uses the same EMPA CubeViewer, with full original
grid rendering and periodic model. A small user-approved two-H2O control root
`d68422eb-d5ba-45be-8ee1-159872eed412` produced threeSCFs, two fragment
optimizations and charge-difference helper `8a5d50b4-48c2-4c20-81e2-b98ffa6a51df`.
The fragment-only walltime stop exposed a missing restart-handler override:
normal GeoOpt/diagonalization already enabled it; it was not a general core
regression. Exactly one separately authorized supported replay reused saved
geometry and preserved other stages. Backend #247 adds the focused override.

A first render segfaulted without headless GL yet was wrongly accepted 0; the
next complete image exposed a camera crop. Preserve both failed/incorrect image
records. Backend #248 validates required render outputs; an existing qualified
headless launcher was bound without a new system-library install. Cubehandler #35
corrected NGL's **rotation after translation**, `R(p+t)` rather than `Rp+t`,
consistently for atoms/grid/plane, with projection tests and coordinated app pins.
The final separately approved 800 × 800 render
`ea877412-98a5-48a1-9ba5-d339e0cab221` passed native/actualGUI/freshreopen,
PNG SHA-256 `31266b364f42d9379dcdfb70a12081e4989a293d73c58f98c8200ca6f7eb0b00`.
No density/geometry was changed to fix the camera. First-load saved-view Restore
timing remains unfixed; the tested settled second Restore is recorded honestly.

### Limits and maintained owners

Keep F01 AFM's scientific map anomaly and T01's constant-current fallback limits;
functional/export success does not establish their missing physical checks.
Home live process display can lag while fresh reopen is correct; no official
Home/widget-base patch was silently installed. Surfaces #355/#356 separately fix
the SCF heading and retired-section links, with 119 targeted tests plus actual
Edit/Store/FromViewer/Show/grouping checks; no scientific formulas changed.
Use app-owned fixes compatible with official dependencies; external #820/#832 still
need review/release. New native faults follow Carlo's explicit retry decision,
not automatic reruns or arbitrary tightened physical tolerances.


## Repository and PR State

- [`cp2k-spm-tools#20`](https://github.com/nanotech-empa/cp2k-spm-tools/pull/20)
  adds NumPy 2 compatibility and merged on 2026-07-15.
- [`cp2k-spm-tools#21`](https://github.com/nanotech-empa/cp2k-spm-tools/pull/21)
  adds skewed in-plane support and remains open. It is still based on the now
  merged NumPy 2 branch and should be retargeted/rebased onto current `main`.
- [`aiidalab-empa-surfaces#300`](https://github.com/nanotech-empa/aiidalab-empa-surfaces/pull/300)
  is an open draft that renders skewed orbital/STM maps in physical coordinates.

## Supported Geometry and Mathematics

The current skewed-cell scope is slab-like:

- Cell vectors `A` and `B` lie in the xy plane.
- `C` is along z.
- General tilted/triclinic cells are rejected rather than processed with wrong
  mathematics.

Key implementation decisions:

- Parse and retain full cell vectors while preserving legacy vector lengths for
  old code paths.
- Convert atom/grid positions through fractional coordinates and evaluate radial
  functions and solid harmonics in Cartesian coordinates.
- For Fourier extrapolation, compute in-plane reciprocal vectors and use the
  physical reciprocal metric `|G_parallel|^2`. The orthogonal expression
  `kx**2 + ky**2` is only its rectangular special case.
- Use the physical step normal to the surface for exponential propagation.
- Transform p-tip finite differences from derivatives along lattice grid axes
  into Cartesian in-plane gradients before mixing s and p tip components.
- Store full evaluation-cell vectors and integrate cube densities with the voxel
  determinant.
- Write cell/grid metadata into STM and orbital NPZ files for downstream
  visualization.

HRSTM contains additional rectangular-grid assumptions and is not yet claimed
to support the complete skewed-cell path.

## Python 3.12/AiiDA 2.8 Surfaces Compatibility Notes

During the early Python 3.12/AiiDA 2.8 surfaces-app port, CP2K geometry
optimization and the SPM family of workflows were tested through the app in the
real AiiDAlab container. Local PKs from that session are intentionally omitted;
they were not durable provenance. The durable outcomes are:

- Geometry optimization needed an AiiDA 2.8 audit of `BaseRestartWorkChain`
  behavior. Future unhandled CP2K failures should preferably pause the process
  when user intervention can make scientific sense, instead of blindly aborting.
- Wavefunction restart discovery must tolerate generating workchains that do not
  expose a direct `inputs.code` link. The surfaces WFN lookup was adjusted after
  a failure in `structure_available_wfn()` and then re-tested by launching a
  workflow whose input geometry came from a previous geometry optimization; the
  existing wavefunction was found and reused.
- STM, PDOS, AFM, and orbital SPM workflows were each manually exercised after
  the compatibility patches. The SPM submission notebooks were also checked for
  WFN-restart handling.
- PPAFM support requires the `ppafm` Python package plus an AiiDA code label
  such as `ppafm@localhost` whose executable wrapper is `run_afm.sh`/
  `run_ppafm.sh` from `aiidalab-alps-files`, with calc job plugin
  `nanotech_empa.afm`. Verify the exact wrapper path and executable name in the
  target installation.
- The surfaces home page notebook launcher icons were refreshed, while
  `handle_cube_files` was kept as an internal/helper notebook rather than a
  top-level app entry.
- The STM result ZIP download bug was diagnosed in the app/viewer layer: the zip
  file could be created, but the download action opened a new browser tab and
  did not transfer the file. Keep this as an app download-path issue, not a
  CP2K workflow issue.

## OT Band Gaps and PDOS Energy References

Open [`aiida-cp2k#230`](https://github.com/aiidateam/aiida-cp2k/pull/230)
fixes a parser error introduced by treating the occupied OT eigenvalue list as
if it also contained the LUMO. CP2K OT output prints occupied and lowest
unoccupied subspaces in separate blocks. The parser now retains occupied values
in `eigen_spin*_au`, stores the separate unoccupied values in
`unoccupied_eigen_spin*_au`, and distinguishes two gap concepts:

- `bandgap_spin*_au` uses CP2K's printed HOMO-LUMO gap when available. If CP2K
  did not print one, the electron-count gap is the fallback.
- `eigenvalue_homo_spin*_au`, `eigenvalue_lumo_spin*_au`, and
  `eigenvalue_bandgap_spin*_au` describe the frontier selected from the known
  electron count across the occupied and unoccupied lists. This remains
  meaningful when smearing causes nominally unoccupied electron-count states to
  appear in CP2K's occupied-subspace block.

If neither a CP2K-printed gap nor an actual LUMO is available, the gap remains
absent rather than silently using an occupied-occupied spacing. A disagreement
between CP2K's printed gap and the electron-count gap produces a non-fatal
warning. For RKS output the printed
spin-1 gap is mirrored to spin 2. The redundant raw printed-gap list was
removed; per-spin fields remain.

Open surfaces
[`#288`](https://github.com/nanotech-empa/aiidalab-empa-surfaces/pull/288)
uses one common energy reference for both spin channels and takes automatic
frontier data from the full-system OT calculation, not the optional
molecule-only diagonalization. The reference is the midpoint between the
highest HOMO across spin channels and the first parsed LUMO from either channel
that lies above that HOMO. Legacy calculations without explicit unoccupied
eigenvalues warn, fall back to the highest HOMO, and offer a manual reference
override. PDOS and orbital viewers state the reference convention and available
frontier values.

Open surfaces
[`#298`](https://github.com/nanotech-empa/aiidalab-empa-surfaces/pull/298)
adds a projection-style selector to the PDOS viewer: filled orbital-projection
areas remain the default, while line-only mode uses the same color convention.
Optional y-min/y-max controls override density-axis limits; empty fields retain
the existing automatic range. Ordinary PDOS/TDOS plotting is unchanged.

## Reactions App Decisions

The reactions interface was split conceptually into separate ReplicaChain and
NEB flows because the shared notebook had become too ambiguous. ReplicaChain was
manually re-tested after the split and the result visualizer ordering was fixed
so replicas display in path order rather than arbitrary AiiDA/link order.

For both ReplicaChain and NEB, add the same `keep periodic` option used by the
geometry-optimization app. Molecular systems may otherwise be automatically
placed into a larger nonperiodic cell with the Martyna-Tuckerman Poisson solver;
that is sometimes excessive, so users need a way to preserve the original cell
and `PERIODIC XYZ`.

NEB input preparation should treat the initial structure as immutable once
selected unless the user explicitly resets it. The refined UI design asks for
the final replica first, then lets users define intermediate replicas either by
node identifier/current visualized structure or by interpolation between neighboring defined
replicas with coefficient in the open interval between the references. The app
must check every replica pair for atom count, species sequence, and atom order:
atoms may move, but their identity/order must not change along the path. The
replica-distance table should update as replicas are defined and each row should
be showable in the viewer.

NEB resources need explicit user help because CP2K distributes replicas across
replica groups. A useful UI helper should show, for example, that 12 replicas
can be divided into three replica groups so each group handles four replicas,
and should display the resulting nodes/tasks per individual replica from the
user's total node and MPI-task inputs.

## Validation Performed

- The standard orthogonal benzene reference produced identical HOMO/LUMO cube
  output before and after the skew-cell changes.
- A synthetic skewed-cell test used the same molecular content as an orthogonal
  reference to expose geometric distortion.
- Real orthogonal and skewed CP2K orbital calculations were run. The scientific
  maps were reasonable, but the old viewer forced both into square frames.
- The surfaces viewer affine transform fixed the display: orthogonal output kept
  its old rectangular path and skewed output used physical Angstrom coordinates
  and the actual in-plane outline.
- Initial production STM output for a skewed system was qualitatively reasonable.
- The p-tip gradient transformation received a dedicated validation commit in
  PR #21.
- PR #21 pre-commit CI was green on 2026-07-30.

## Viewer Boundary

The orbital/STM series viewer previously used `imshow(extent=...)` with only
`x_arr` and `y_arr`, deforming skewed cells. Surfaces PR #300 applies an affine
transform from `dv_vectors` and `origin` and uses the same geometry for screen
plots and PNG export.

The cube plane slicer was deliberately not modified. It already samples
Cartesian planes through the inverse full cube-cell matrix and applies periodic
wrapping, so an orthogonal slicing plane can show correct replicas of a skewed
periodic cell. Re-test this if cubehandler changes.

## Vacuum Slice and Ionization Diagnostic

A production STM job failed in `find_vacuum_level_naive()` because atoms were
split across z=0 and z=L by periodic wrapping, leaving the assumed vacuum slice
empty. The physical remedy is to unwrap/center the slab or molecule so the
vacuum region is meaningful before running STM.

The ionization-potential estimate occurs after wavefunction extrapolation and is
printed as a diagnostic. Extrapolation itself uses the Hartree plane. Therefore
skipping the estimate when no valid vacuum slice exists does not alter the
already extrapolated orbitals, but the warning must remain explicit because the
structure placement may still be scientifically unsuitable for STM analysis.
A defensive guard must not be presented as validation of the input geometry.

## Daint Development Setup

The development profile contained skew-suffixed code labels on 2026-07-30,
including `stm-1.5.0-skew`, `overlap-1.5.0-skew`, and
`hrstm-1.5.0-skew` on `daint.alps_lp83`. They were intentionally separated from
released codes. Verify wrapper paths, source commit, uenv, and computer before
reuse; do not infer code contents from the label alone.

The separate Surfaces `v2.0.0a0` preview uses
`cp2k-spm-tools` commit `8bb2a13fd73af12c7ee5ec1eb688a3b07ed89276`,
whose `integration/surfaces-v2.0.0a0` branch head was re-verified on 2026-08-14.
The ALPS preview configuration checks out that commit detached into
`/users/<cscsuser>/src/cp2k-spm-tools-surfaces-v2.0.0a0` and installs
separate wrappers/codes, including label
`stm-surfaces-v2.0.0a0-8bb2a13`. Stable SPM source directories, wrappers, and
code labels remain untouched. The CP2K executable is supplied by the CSCS uenv;
this preview does not justify compiling CP2K locally.

The preview package test suite passed all 18 tests. Separately, the localhost ARM64 bootstrap used the same pinned commands and a packaged CP2K runtime; a real geometry optimization and CubeHandler calculation finished successfully. Raw CP2K package extraction required a prefix-local `mpirun` link and verification of the actual `CP2K_DATA_DIR`. The relocation-only PMIx missing-help-file diagnostic was harmless after MPI execution was confirmed. See `references/local-development-codes.md` for the recipe and durable UUIDs. This integration deployment
is temporary and commit-pinned while the constituent SPM, parser, workflow, and
viewer PRs remain independently reviewable. The full release/install contract
and remaining pinned repositories are recorded in the platform topic.

## October 11/12 parser and release audit

**Superseded as current status** by the October 14 merge/parser records below.
The old conflicts, red CI and pending SPM merges remain historical evidence.

[aiida-cp2k#232](https://github.com/aiidateam/aiida-cp2k/pull/232) merged
September 24 as `e5b0f509446fa93c2023bfeda78cf0a6ce1549d0`; CI restoration is
no longer an unmerged prerequisite. Optional-output-tools
[#231](https://github.com/aiidateam/aiida-cp2k/pull/231) remains open/mergeable
at `02ab68f61aa64af55c00f4f105ef6d689e2bb487`, review-required. Its red result
is the August run with deprecated cache actions and unresolved Sphinx links;
refresh current main and rerun before evaluating parser health. Latest
published CP2K plugin remains v2.1.1 at the October 11 release check.

OT/unoccupied-gap [#230](https://github.com/aiidateam/aiida-cp2k/pull/230) is
open at `d51a715ae6ee627e9864f124909015e4ee6987f1`, with green historical
checks but conflicts against current main and review required. Preserve
printed CP2K gaps versus separately named electron-count gaps and test
RKS/UKS, OT unoccupied states, smearing and legacy outputs while refreshing it.
Do not carry its older incidental CI fixes over the current main configuration.

SPM #21 remains open against the merged NumPy-2 branch; Surface #300 remains
the draft skewed-map consumer, and #322 adds lifecycle changes to the same
plotter area. Coordinate their full diffs and regressions before release.
The [platform audit](aiida-aiidalab-platform.md#surface-release-and-component-cleanup-audit-2026-10-1112)
is a proposed action path, not new numerical validation or deployment.

## October 13 native SCF and STM validation

The user approved orthogonal/skewed benzene SCFs and explicitly accepted
Gaussian-basis WFN reuse **provided a fresh SCF follows the restart**. Native
CP2K 2023.1 validation used the assembled SPM source
`9a34a25263684757a24ee4143145bef94e478d3b`, Python 3.12.11, NumPy 2.5.2,
SciPy 1.18.0, ASE 3.29.0 and mpi4py 4.1.2. This is the numerical reference
revision; do not relabel it as an untested later source.

Benzene used PBE/DZVP-MOLOPT-GTH/GTH-PBE, 600 Ry and `EPS_SCF 1e-8`, with
14 Å orthogonal and 81.7867893-degree skewed cells. Skewed restarted and
atomic-guess SCFs converged and differed in energy by **8.74 micro-eV**.
Independent native CP2K cube density relative-L2 errors were at most
**6.12e-5** (0.00612%); orbital amplitudes were below approximately 0.022%.
The cube comparison accounted for stride 10. Twelve independent analytic
Fourier-mode checks gave maximum decay error **2.06e-15**. Fresh skewed STM
serial/two-rank MPI results agreed within the strict numerical checks.

Both s- and p-tip maps were compared. These runs are **not an independently
cell-converged orthogonal/skewed reference**: increasing the cells to 18 Å
reduced the gap difference from 48.1 to 33.3 meV, and representative s-tip map
relative-L2 differences remained as large as approximately 21%, down from
approximately 29% at 14 Å. SCF convergence does not remove cell-shape/
electrostatic convergence errors. The unchanged example uses CELL periodicity
XYZ with POISSON NONE/MT; no Poisson solver or physical input was silently
changed to make the comparison pass. Real spin-polarized skewed STM and HRSTM
remain separate validation work.

The local validation archive includes inputs, WFNs, native references,
comparison reports and checksums. It is retained as a local artifact, not a
published benchmark dataset. Graphene unfolding and equivalent-cell evidence
are recorded in [the unfolding topic](cp2k-unfolding-sparse-overlap.md#october-14-merged-tools-and-form-contract).

## October 14 SPM merges, threshold guard and memory follow-up

Fresh GitHub state verifies all five requested PRs **merged October 14**:
[geometry #24](https://github.com/nanotech-empa/cp2k-spm-tools/pull/24),
[core #32](https://github.com/nanotech-empa/cp2k-spm-tools/pull/32),
[CLI #33](https://github.com/nanotech-empa/cp2k-spm-tools/pull/33),
[frontends #34](https://github.com/nanotech-empa/cp2k-spm-tools/pull/34), and
[skewed STM #21](https://github.com/nanotech-empa/cp2k-spm-tools/pull/21).
#24/#32/#33/#34 share the recorded main merge
`af8b4336b8adffd512b0e8b974646c1a835ede11`; #21 merged as
`6ea416ade4d59f9cae3f88e6c22fee012b8c39bc`. Their completed four temporary
worktrees/local branches were cleaned up with the user's approval after
checking that their commits were preserved. The old pending-#21 and
requested-split gates are superseded by the authoritative merged state.

The latest published release remains **v1.6.0 (September 24)**, predating
these merges. Use a transparent interim source identifier until a new official
release is identified/tested, then name/package wrappers after that release.
Do not interpret the current `surfaces-v2-09139b5` wrapper identifier as an
official SPM version. Standalone SPM's supported Python floor is >=3.11;
v1.5.0 is the separately preserved Python-3.9 candidate.

[Issue #31](https://github.com/nanotech-empa/cp2k-spm-tools/issues/31) is still
open and is addressed by [PR #36](https://github.com/nanotech-empa/cp2k-spm-tools/pull/36),
open/green at `09139b5c674275fd240e3c4541f275575e784891`. A negative overlap
threshold retained every printed entry, including 636 explicit zeros in the
58-by-58 reference. The user chose an error rather than an absolute-value
coercion/warning. The library rejects it before file I/O; the CLI reports
argument error/exit 2 without writing an NPZ. Zero and positive thresholds
retain their behavior/schema. All **136 tests** and hooks pass; the three new
negative-threshold cases fail before the fix. Surfaces' `BoundedFloatText`
uses `min=0.0`; negative thresholds are also blocked in the GUI.

[Issue #10](https://github.com/nanotech-empa/cp2k-spm-tools/issues/10) remains
open. Orbitals are initially distributed across MPI ranks, then redistributed
spatially for STM; gradient calculation/temporary arrays increase p-tip memory
before that redistribution. The user wants unchanged results and substantially
lower memory, distributed among tasks where necessary, preferring to avoid
large allocations altogether. A **local helper-batching prototype**, not a
committed implementation, was bitwise identical for synthetic orthogonal/skewed
float32/float64 cases with 24 orbitals and reduced measured temporary-allocation
peaks by approximately 76-79%. This is not total RSS, production MPI scaling
or complete before/after STM validation. A canonical implementation and
real serial/MPI memory/result comparisons remain separate work and do not
block the selected release bundle. The external question in issue #18 was
explicitly excluded from this cleanup.

## October 14 aiida-cp2k gap-parser correction

The current [#230](https://github.com/aiidateam/aiida-cp2k/pull/230) head is
`407f3b1108e2a95d6869d72c6d4bcc5a024d6814`, based on current main
`aab49eef9113a9d56d3e7dda55b1ffbb385b36bf` including #232/#229. The old
CI conflict was resolved without carrying obsolete incidental workflow fixes.
A subsequent realistic review found that repeated MO printouts replaced
eigenvalues but retained the first gaps and invented spin 3/4/etc. fields.
The user approved the focused scientific-metadata correction before patching.

At each new occupied spin-1 block, clear the previous occupied/unoccupied
eigenvalues and printed gaps and restart gap numbering. CP2K's UKS gap lines
are consecutive **after both spin subspaces**; they cannot be assigned from
the last eigenvalue header alone. Retain only quantities present in the latest
group when output is interrupted. Existing printed-gap/electron-count gap
definitions, RKS mirroring, missing-LUMO behavior and genuine smearing warnings
remain unchanged.

**Trajectory clarification requested by the user:** `motion_step_info` already
stores arrays of per-step energy/cell/SCF quantities and those arrays are
unchanged. `eigen_spin*_au` was already latest-printed-group-only before the
fix; there was no `eigenvalues[step]` history to remove. Complete-output
eigenvalues are unchanged. The fix aligns the gap with that same orbital
group and avoids borrowing stale missing values on interrupted output.
No stored AiiDA nodes/attributes were rewritten.

Validation: **28 parser tests passed**, with all **8 new regressions failing
on the pre-correction parser**. The temporary combined #234/#231/#230 source
passed **35 parser/optional-tools/XYZ tests** and merged cleanly. Native
CP2K 2023.1 RKS H2, UKS H2 and doublet UKS H3 runs each had three converged
SCFs (initial plus two deliberately limited geometry iterations). H2's
correct final gap was approximately **11.7912 eV**, versus the earlier
**7.2180 eV** wrongly stored before the fix; H3's distinct final gaps were
**9.586630 / 9.049087 eV** in the correct spin channels. Other parsed
quantities, including motion arrays, were exactly unchanged; false mismatch
warnings disappeared. Native numerical excerpts and their provenance are
committed as regression fixtures. These are parser reproducers, not converged
geometry benchmarks.

[Full CI at this exact head](https://github.com/aiidateam/aiida-cp2k/actions/runs/38584480565)
passed **72 tests in each Docker job**, plus docs and pre-commit. Those current
main Docker jobs still actually install core 2.6.3 on Python 3.9 despite their
older matrix labels; #234 corrects that mismatch. The local combined tests used
Python 3.12.11/core 2.9.2 with fresh command-scoped AiiDA state. The temporary
combined worktree was removed; the open canonical PR checkout remains clean.

#234 (`97123dabe38b1db70ee0b075edc1b68b1375ae6a`) and #231
(`81c01e7fcd902440964d8a93c0040b4793c60cfa`, based on #234's
`ci/test-aiida-2.9.2` branch) remain open/green. #234 makes actual core versions
CI-selected, tests 2.8/2.9.2 and sets Python >=3.12/core >=2.8,<3; #231 makes
cp2k-output-tools optional. Sasha was asked to prioritise **all three** in the
[updated #230 comment](https://github.com/aiidateam/aiida-cp2k/pull/230#issuecomment-6170666439).
#230 is mergeable/review-required, not merged. Latest plugin release remains
v2.1.1. The backend's old `bc927019` preview does not contain this new fix;
review/release/pin replacement remain the established next steps.

## Open Follow-Ups

- #21/#24/#32/#33/#34 are merged. Review/merge #36 and identify/test the new
  official SPM release before replacing temporary source pins/wrapper names.
- Keep #10's memory optimization separate; validate full before/after results,
  real memory measurements and MPI distribution before making performance claims.
- Continue cell/electrostatic convergence and real spin-polarized skewed STM
  comparisons when requested; the dated native tests above are not a fully
  converged benchmark.
- Continue NEB UI validation after the refined endpoint/intermediate-replica
  workflow; keep atom identity/order validation mandatory before submission.
- Re-check surfaces ZIP download actions in nbclassic after any viewer/download
  helper changes.
- Finish review/release of `aiida-cp2k#234/#231/#230`, then verify new and legacy PDOS energy
  references against full-system OT outputs with and without smearing.
- Audit and implement HRSTM skewed-grid support separately.
- Finish surfaces PR #300 review and remove the tool-centered branch name in
  future follow-up branches.
- Replace skew development wrappers with released codes, then update Daint setup
  repositories.

## October 27 multi-file orbital bases and merge

The user chose full multi-file support while reviewing backend #204.
[cp2k-spm-tools #41](https://github.com/nanotech-empa/cp2k-spm-tools/pull/41)
merged first as `ff820779ea6ce29c1066a4a3ca04af0ca825699a`, followed by
[backend #204](https://github.com/nanotech-empa/aiida-nanotech-empa/pull/204).
The reviewed SPM head was `e8008f38d7b1743b0ea9b10d4d6defbd9b54bebe`.

`cp2k-overlap-from-wfns --basis_set_file1/--basis_set_file2` accepts one or
several ordered filenames; `read_basis_functions` accepts a filename,
PathLike or ordered sequence. First matching definitions win, including header
aliases, matching CP2K's search order. Missing definitions report affected kinds
and searched files. Coefficient normalization and overlap/grid mathematics
were preserved. The backend independently selects the contributing files for
the slab and molecule and checks missing definitions before SCF submission;
one-file builder inputs retain their previous scalar form.

[Native CI](https://github.com/nanotech-empa/cp2k-spm-tools/actions/runs/40539117801)
passed all **207 tests** with real OpenMPI, including WFN/skewed-cell and MPI
redistribution checks; lint/format checks passed. Locally, 12 new reader/CLI
regressions passed with only the unavailable MPI import replaced. A separate
before/after audit found **2,130 exponent/coefficient arrays exactly equal**
across 71 defined PBE and 71 PBE0 element sets, including equivalent split files
and ADMM-first PBE0 input. This is existing-data equivalence, not a fresh SCF.

Multi-file overlap needs an SPM executable containing #41; merging did not
install it or create an official release. Do not invent a minimum release
version. No dependency constraints, parameter data or scientific defaults were
changed by #41. The separate old PBE missing-basis mismatch and the pause until
Monday, 2 November, are recorded in the
[platform handoff](aiida-aiidalab-platform.md#october-27-backend-merges-and-paused-handoff).

## October 31 PBE0 extraction and parser follow-up

Sasha created `split/pr-a10a-pbe0-scf-settings` on October 30 at
[e9e040be27c30157c4aa8e6372e53b06b5f791ff](https://github.com/nanotech-empa/aiida-nanotech-empa/commit/e9e040be27c30157c4aa8e6372e53b06b5f791ff).
It changes four files, has no PR/check runs yet and remains unmerged. The main
numerical defaults match the user's existing #205: EPS_PGF_ORB 1e-32, inner/outer
MAX_SCF 20/100, FULL_KINETIC, ADMM NONE/PBEX, PBE0 D3 reference and MAX_ITER_LUMO
5000. It retains removal of ASPC and conditional D3 preservation in the
diagonalization WorkChain. This is a source comparison, not new SCF validation.

His smaller implementation updates the existing SCF block rather than replacing
it. Several #205 convenience/override keys (`ot_diis`, `eps_scf`,
`outer_scf_eps_scf`, `scf_guess`) and the filename-quoting helper are absent in
this extracted branch. Check their intended ownership when recombining the
components; do not blindly replace the maintained implementation. No orbital
basis/potential data were changed by this extraction.

Backend [#206](https://github.com/nanotech-empa/aiida-nanotech-empa/pull/206)
merged October 30 after Sasha extended the original four-line correction.
`common_utils.read_retrieved` returns supported missing/read exit codes for GW
stdout, NEB stdout and NEB restart files. Incomplete GW output now returns
ERROR_OUTPUT_INCOMPLETE instead of raising a custom exception. Tests cover six
missing/unreadable combinations plus one incomplete-output case. This supersedes
the earlier pending four-case version; the PBE0 extraction was not part of that
merge.

Attribution matters: #206's October 27 16:51 UTC force-push is attributed to
`yakutovicha` in the PR timeline, with unchanged parser/test contents at that
refresh. GitHub being the commit committer alone did not establish who triggered
it. October 30 was substantive follow-up work. Further review remains paused
until the [Monday handoff](aiida-aiidalab-platform.md#october-31-dependency-refresh-and-monday-handoff).

## November 4: memory and basis support status

**Current source verification, not a new numerical rerun.** SPM #36/#37/#38/#41/#42
are merged; #38 closed memory issue #10 and #36 closed threshold issue #31.
The user chose a clear error for negative thresholds, with nonnegative GUI
validation, rather than silently taking the absolute value. The release remains
v1.6.0, predating these fixes. Retain a verified source worker until a release
contains them; merging source does not update existing HPC executables.

[SPM #38](https://github.com/nanotech-empa/cp2k-spm-tools/pull/38) distributes spatial
slabs with one x-plane halo on either side, then evaluates gradients one orbital
at a time. It avoids full gradient stacks and their second redistribution while
preserving centered internal/one-sided physical-edge differences and the skewed
Cartesian transformation. Native orthogonal/skewed benzene STM/STS and orbital
archives were bitwise identical before/after on the same WFN inputs with 1/2
MPI ranks. The recorded suite passed 191 tests, including real 2/4-rank cases.
For a fixed 24-orbital 160×96×64 float64 problem, largest-rank peak RSS changed
1523.9→661.3 MiB (one rank), 848.9→371.6 (two), 459.3→226.2 (four). These are
workload-specific measurements, not a guarantee or a new cell-convergence study.
No downstream AiiDA/app interface changes were required for the memory fix.

#41's ordered basis reader is extended by
[SPM #42](https://github.com/nanotech-empa/cp2k-spm-tools/pull/42) to actual STM/HRSTM
CLI argument parsers. One-file invocations remain valid; multiple contributing
orbital files reach the reader in CP2K search order. #42 passed 211 native-CI
checks. Backend #204/#205 consume these contracts, and ALPS #11 uses source
`a0e486a12ad0102c6af5f9a9572c2449ec26e81e`. Preserve the 2,130-array equality
and 207-test #41 evidence above as its separate dated validation.

The October pause is historical: backend #205/#206/#207 and Sasha's PBE0 #234
are merged. Published aiida-cp2k 2.2.1 satisfies the parser/dependency release
gate; app dependencies were updated through backend #237, Surfaces #333 and
Nanoribbons #92. Missing-LUMO versus zero/overlapping-gap semantics and the
shared DFT Poisson changes are summarized in the
[current platform handoff](aiida-aiidalab-platform.md#november-4-empa-merge-and-release-continuation).
Dedicated GW/image-charge review and the final combined scientific/ALPS
acceptance remain open. The prior pending #36/#10/#31 and upstream CP2K release
claims are superseded, not reasons to recreate PRs.

## Update History

- 2026-12-02 — [Saved camera and original render](#december-2-saved-camera-and-original-render).

- **2026-11-27:** Recorded STM/STS map, sampling and periodic export semantics.

- **2026-11-14:** Modern Surfaces/NEB/PDOS/shared cube and Nano original-cube/LDOS corrections merged and scoped actualGUI/native checks completed; scientific and timing limits retained. Earlier dated science retains its original source identity; no test was rerun by this memory update.

- **2026-11-04:** Preserved unpublished multi-file/PBE0 reviews; superseded memory/threshold and CP2K release gates with verified merges, exact memory evidence and remaining deployment/scientific limits.

- **2026-10-31:** Recorded Sasha’s unmerged PBE0 extraction, matching numerical defaults and missing optional controls, extended merged #206 and corrected refresh attribution.

- **2026-10-27:** Recorded merged multi-file basis reader/CLI #41, backend #204 coupling, exact coefficient equivalence, native 207-test CI and the release/deployment distinction.

- **2026-10-14:** Rechecked the five SPM merges and pending #36/#31/#10;
  imported native SCF/cube/STM validation with cell-convergence limits and
  the memory prototype's actual scope. Recorded #230's approved repeated-block
  correction, unchanged per-step arrays, exact CI/test heads, Sasha's urgent
  three-PR review request and the unchanged downstream preview pin.

- **2026-10-12:** Recorded merged CP2K #232, stale #231 CI, #230 conflicts
  despite historical green checks, and the coupled SPM/Surface review path.
  Kept earlier scientific validation explicitly dated.

- **2026-08-15:** Cross-linked the validated ARM64 localhost CP2K/SPM bootstrap and its MPI, data-directory, and relocated-PMIx findings.

- **2026-08-14:** Added the exact `cp2k-spm-tools` commit, isolated Daint source
  path/code-label policy, and validation used by the Surfaces `v2.0.0a0`
  preview.

- **2026-07-30:** Initial import; PR state and ionization/extrapolation code path
  re-verified.
- **2026-07-30:** Added durable notes from the Python 3.12/AiiDA 2.8 surfaces
  compatibility session: WFN restart lookup, SPM workflow testing, PPAFM setup,
  reactions-app split, NEB replica validation, and resource-helper decisions.
- **2026-07-30:** Added the OT occupied/unoccupied parser contract from
  `aiida-cp2k#230` and the shared-spin PDOS/orbital reference policy from
  surfaces #288.
