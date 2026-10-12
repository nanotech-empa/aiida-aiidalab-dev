# CP2K SPM Tools and Skewed Cells

- **Status:** NumPy 2 support merged; skewed-cell implementation and viewer remain open
- **Last updated:** 2026-10-12
- **Last verified:** 2026-10-11/12 for CP2K #230/#231/#232 and the skewed-tools/viewer PR state; mathematical and real-run evidence below retains its original dates.
- **Related topics:** [platform](aiida-aiidalab-platform.md), [CP2K unfolding](cp2k-unfolding-sparse-overlap.md), [spin systems](spin-polarized-systems.md)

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

## Open Follow-Ups

- Rebase/retarget PR #21 onto current `main` and re-run its orthogonal and skewed
  tests.
- Review the vacuum-slice diagnostic commits carefully before merge so guards do
  not hide invalid physical setup.
- Complete real STM, orbital, mixed s/p-tip, and spin-polarized comparisons.
- Continue NEB UI validation after the refined endpoint/intermediate-replica
  workflow; keep atom identity/order validation mandatory before submission.
- Re-check surfaces ZIP download actions in nbclassic after any viewer/download
  helper changes.
- Finish review of `aiida-cp2k#230`, then verify new and legacy PDOS energy
  references against full-system OT outputs with and without smearing.
- Audit and implement HRSTM skewed-grid support separately.
- Finish surfaces PR #300 review and remove the tool-centered branch name in
  future follow-up branches.
- Replace skew development wrappers with released codes, then update Daint setup
  repositories.

## Update History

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
