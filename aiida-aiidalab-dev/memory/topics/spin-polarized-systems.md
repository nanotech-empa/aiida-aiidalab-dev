# Spin-Polarized Systems

- **Status:** Collinear spin validated in QE and CP2K unfolding paths; broader spin modes remain open
- **Last updated:** 2026-09-29
- **Last verified:** 2026-09-29 for the XPS builder regression; 2026-07-30 for the other electronic-structure paths
- **Related topics:** [QE unfolding](qe-banduppy-unfolding.md), [CP2K unfolding](cp2k-unfolding-sparse-overlap.md), [CP2K SPM](cp2k-spm-skew-cells.md), [ITensor spin chains](itensor-spin-chains.md)

This is a cross-cutting index. Detailed implementation belongs in the relevant
scientific topic and repository.

Quantum spin-chain calculations implemented with Julia/ITensor are a distinct
many-body topic rather than an extension of the electronic-structure spin
channels indexed here. Their physics, checkpointing, and Daint orchestration
are recorded in [ITensor spin chains](itensor-spin-chains.md).

## QE and BandUPpy

- Collinear spin is detected from the source QE bands calculation; the
  submission UI does not require a redundant spin selector.
- The folded QE calculation preserves the source spin setup.
- BandUPpy processing and retrieved state contain separate up/down channels.
- The viewer supports channel-specific plots and a combined up/down view.
- A real collinear spin-polarized supercell workflow completed with both channels
  visible.
- The pristine reference calculation must preserve a physically meaningful
  magnetic configuration. Charge and magnetization policies must not be inferred
  solely from the defective supercell total charge.

Noncollinear magnetism and spin-orbit coupling have not been validated and must
not be claimed as supported.

## QE XPS builder

Ready-for-review
[aiidaplugins/aiida-qe-xspec#55](https://github.com/aiidaplugins/aiida-qe-xspec/pull/55)
retains the spin-system correction that allows `tot_magnetization` without
injecting `starting_magnetization`. Its isolated builder regression passes on
Core 2.8/AQE 5.0 and Core 2.9.2/AQE 5.1. The completed full QE-app XPS smoke
test on 2026-09-29 was nonmagnetic; it validates host/app plumbing and must not
be cited as a spin-polarized XPS calculation.

## CP2K Sparse Unfolding

A real spin-polarized PBE test with 287 atoms and 5027 AOs produced separate
spin arrays. The PR #30-adapted implementation and the current reference CLI
were bit-for-bit identical for both spins when run on the same WFN and overlap
matrix.

The historical all-unit-weight result was an AO mapping failure affecting both
spin channels, not evidence that spin channels were equivalent. See
[CP2K unfolding](cp2k-unfolding-sparse-overlap.md#historical-all-unit-weight-bug).

## CP2K STM, Orbitals, and Tips

- CP2K grid-orbital extrapolation loops over spin channels.
- HOMO diagnostics must inspect valid channel-specific HOMO indices and selected
  orbital windows.
- Mixed s/p-tip derivatives require the same Cartesian transformation for every
  spin channel in skewed cells.
- Real skewed-cell spin-dependent STM/STS comparisons remain incomplete.

## CP2K PDOS and Orbital Energy Reference

- Shift both spin channels by one common reference; never align alpha and beta
  independently.
- Obtain automatic frontier values from the full-system OT step, even when the
  PDOS workflow also diagonalizes an isolated molecule or fragment.
- Find the highest HOMO across both channels, then the first parsed LUMO from
  either channel that lies above that HOMO. Use their midpoint as the automatic
  reference.
- A LUMO from one channel may lie below the other channel's HOMO and therefore
  need not lie above the common reference. What must never occur is an occupied
  frontier above the chosen reference.
- For legacy outputs without explicit unoccupied eigenvalues, warn and use the
  highest HOMO as the automatic fallback; retain a manual reference override.
- Keep CP2K's printed gap separate from the electron-count frontier gap,
  especially under smearing.

## PythTB Nanographene Hubbard Prototype

The local `/home/jovyan/apps/aiidalab-tb` prototype includes a collinear Hubbard
mean-field option for finite and 1D periodic carbon-only PythTB models. For 1D
periodic ribbons, the SCF occupation step must preserve equal up/down filling in
the absence of SOC or an external magnetic field. A global fill of the lowest
spinful eigenvalues allowed tiny numerical spin-block asymmetries to be
amplified, producing visibly split near-degenerate bands. A temporary plotting
collapse was rejected because it hid the physics issue. The implemented fix is
`spin_balanced_occupations()`, which fills spin-up and spin-down channels
separately with equal occupation before updating the periodic mean-field
densities. A representative 1D nanoribbon with `U=3` then showed the expected
spin-degenerate band plot with a Hubbard gap opening.

Open physics follow-up: equal spin filling may not be sufficient for every
magnetic ribbon. If small splitting reappears, the next safe step is to enforce
or explicitly choose the spatial AFM symmetry of the ribbon density rather than
applying any plotting-time band collapse.

## Viewer Requirements

- Never silently sum spin channels unless the control explicitly requests a
  combined view.
- Legends and colors must distinguish channels.
- Energy references and shifts must be applied consistently to both channels.
- Projection arrays must retain spin indices through serialization, retrieval,
  and plotting.
- A calculation being collinear does not guarantee equal numbers of MOs in the
  two channels; array handling must not assume identical shapes.

## Open Follow-Ups

- Validate QE noncollinear and SOC workflows before adding UI claims.
- Define pristine-reference charge and magnetic-state controls for defect
  unfolding.
- Extend production tests for spin-polarized skew-cell STM and mixed tips.
- Add focused regression tests for unequal up/down MO counts and projection
  serialization.

## Update History

- **2026-09-29:** Recorded the AQE 5 XPS builder regression for
  `tot_magnetization` without `starting_magnetization`, while keeping the
  nonmagnetic end-to-end QE-app run distinct from spin validation.

- **2026-09-02:** Added the cross-link to the distinct Julia/ITensor quantum
  spin-chain workflow topic; do not conflate it with collinear
  electronic-structure spin channels.

- **2026-07-30:** Initial cross-topic import from QE, CP2K unfolding, and SPM
  development work.
- **2026-07-30:** Added PythTB nanographene Hubbard prototype spin-balance
  notes: spinful bands should remain degenerate without SOC/external field, and
  the solver now enforces equal up/down filling rather than hiding splitting in
  the plot.
- **2026-07-30:** Added the shared CP2K spin-channel PDOS/orbital energy-reference
  rule and its legacy fallback.
