# CP2K SPM Tools and Skewed Cells

- **Status:** NumPy 2 support merged; skewed-cell implementation and viewer remain open
- **Last updated:** 2026-07-30
- **Last verified:** 2026-07-30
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

## Open Follow-Ups

- Rebase/retarget PR #21 onto current `main` and re-run its orthogonal and skewed
  tests.
- Review the vacuum-slice diagnostic commits carefully before merge so guards do
  not hide invalid physical setup.
- Complete real STM, orbital, mixed s/p-tip, and spin-polarized comparisons.
- Audit and implement HRSTM skewed-grid support separately.
- Finish surfaces PR #300 review and remove the tool-centered branch name in
  future follow-up branches.
- Replace skew development wrappers with released codes, then update Daint setup
  repositories.

## Update History

- **2026-07-30:** Initial import; PR state and ionization/extrapolation code path
  re-verified.
