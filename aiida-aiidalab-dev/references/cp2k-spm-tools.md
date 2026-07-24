# CP2K SPM Tools Notes

## Package Identity

- Use the `cp2k-spm-tools` distribution and the `cp2k_spm_tools` import package.
- Inspect the active editable checkout and module path before testing; do not assume the installed distribution and source tree match.
- Keep changes to post-processing, HRSTM, unfolding, and command-line tools in this repository unless an AiiDA workflow or app contract also needs a coordinated update.

## CP2K Unfolding Ownership

- `cp2k-spm-tools` owns the reusable scientific implementation, CP2K WFN and
  overlap IO, primitive/supercell mapping, k-path and PDOS helpers, plotting and
  widget helpers, and the serial/MPI command-line entry points.
- `useful-notebooks` may contain a thin notebook frontend and manual regression
  harness, but must not duplicate the reusable unfolding package or console
  scripts.
- `aiida-nanotech-empa` owns the unfolding CalcJob and workflow contract,
  including command arguments, retrieved filenames, and provenance.
- `aiidalab-empa-surfaces` owns submission and result-viewer behavior.
- `aiidalab-alps-files` owns Daint wrappers and AiiDA code registration; also
  check `aiidalab-empa-setup` when its setup consumer must change.
- Before declaring the work complete, compare every related PR head and remote
  branch in all of these repositories. Link the PR stack and verify that the
  executable arguments and output filenames agree end to end.

## STM/STS Geometry Assumptions

- The STM workflow treats x/y as periodic and z as non-periodic in the evaluated grid.
- Structures must be contiguous along z. Atoms split across `z ~ 0` and `z ~ Lz` by PBC are not safe for STM post-processing.
- The topmost atom, height above surface, Hartree extrapolation plane, and vacuum diagnostics use simple z min/max logic.
- Centering/wrapping may not unwrap a molecule or slab split across the non-periodic direction.

## Skewed In-Plane Cells

- In-plane skew requires using the physical reciprocal metric for FFT decay and physical coordinates for visualizers.
- A square-looking array plot can be wrong for a skewed physical cell; viewers should preserve physical coordinates/aspect.
- Check both a 90 degree reference and a skewed-cell counterpart with the same physical object.

## Diagnostics vs Computation

- Hartree planes used by extrapolation are computationally relevant.
- Optional ionization-potential printouts are diagnostics; if they fail, the warning must not imply the STM result is automatically valid.
