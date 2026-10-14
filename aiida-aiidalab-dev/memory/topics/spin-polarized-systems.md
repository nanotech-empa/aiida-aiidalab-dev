# Spin-Polarized Systems

- **Status:** Collinear spin validated in QE/CP2K unfolding and the audited PythTB MFH case; broader spin modes remain open
- **Last updated:** 2026-10-14
- **Last verified:** 2026-10-14 for the CP2K gap-parser spin channels and trajectory contract; 2026-09-30 for the PythTB app conventions and committed validation evidence; 2026-09-29 for the XPS builder regression; 2026-07-30 for the other electronic-structure paths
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
- **Verified October 14:** aiida-cp2k #230 now keeps printed gaps and
  occupied/unoccupied eigenvalues from the same latest printed MO group and
  restarts spin numbering at each new group. Native doublet H3 confirms the
  distinct spin gaps stay in their correct channels; partial UKS output must
  not borrow the other channel from an earlier geometry. Per-step motion
  arrays are unchanged, and eigenvalues were already latest-group-only.
  See [the parser evidence](cp2k-spm-skew-cells.md#october-14-aiida-cp2k-gap-parser-correction).

## PythTB Nanographene Hubbard and Wannier Models

**Verified 2026-09-30.** The private
[nanotech-empa/aiidalab-tb](https://github.com/nanotech-empa/aiidalab-tb)
app implements finite and 1D collinear carbon-pz models. Repository heads,
UI/serialization design and runtime constraints are recorded in the
[platform topic](aiida-aiidalab-platform.md#pythtb-tight-binding-aiidalab-app).
This is separate from the old `aiidalab-empa-tb-mfh` app.

**Correction to the July 30 note:** equal total up/down populations are the
current periodic solver's occupation constraint, not a general consequence of
having no SOC or external field. Equal populations do not guarantee equal
spin-resolved bands for every magnetic structure. The former suggestion that
all such bands should be degenerate is superseded. Never collapse, average or
relabel bands to enforce apparent agreement. Choosing a staggered seed or
spatial magnetic symmetry would be a scientific-model decision requiring review.

Current conventions:

- The input hoppings are signed Hamiltonian elements: enter **-2.7 eV** for
  nearest-neighbor t1; there is no additional leading minus sign in the app.
  One orbital is retained per carbon; hydrogen is omitted from the pi model.
  Bare onsite energies are zero and no distance-dependent rescaling is applied.
- Hubbard onsite terms are `U*n_opposite`. The default display subtracts **U/2**
  (1.62 eV at U=3.24), with a raw-energy option. This is a common neutral-Hubbard
  reference, not a computed Fermi level for arbitrary hopping models. It changes
  plotted energies, not occupations, the Hamiltonian or eigenvectors; both spin
  channels and Wannier windows use the same reference.
- Half filling means one electron per carbon. Periodic SCF uses
  `spin_balanced_occupations()` with equal total spin populations; the finite
  solver fills the lowest levels across spins. Mixing is 0.3 and initial local
  moments are random with seed 123. The internal `afm_random` name does **not**
  implement a staggered bipartite seed. Convergence is maximum per-site,
  per-spin occupation change **after mixing**, default 1e-5, up to 200 steps.
- Up/down/Both bands are obtained from the separate collinear spin blocks.
  Alternating indices of spinful degenerate eigenvectors are not a valid spin
  assignment. Unconverged plots are explicitly provisional and cannot feed
  Wannierization. Convergence alone does not establish the magnetic ground state.

The committed
[nearest-neighbor audit](https://github.com/nanotech-empa/aiidalab-tb/tree/8b5db9fbfbd449a69f690675e6bc428b6ba06e11/validation/2026-09-30/nearest-neighbor)
uses C104H32 (104 carbon orbitals), effective PBC T/F/F, cell length
17.312057771247 angstrom, t1=-2.7 eV, U=3.24 eV, bond tolerance 0.1 angstrom,
shell tolerance 0.12 angstrom and 37 full-BZ SCF points without repeated endpoints.
It confirms 140 first-shell bonds spanning 1.387255–1.474643 angstrom, with
32 degree-two and 72 degree-three carbon sites. Independent ASE neighbor
construction and NumPy spin-block SCF, using the same seed/mixing, match the
app eigenvalues to 4.44e-14 eV and densities to 1.11e-15. This is implementation
agreement, **not** a quantitative reproduction of the colleague's screenshot.

The default 1e-5 threshold converges in 42 steps, residual 9.1117718e-6. A
1e-8 random-seed reference takes 263 steps; a 200-step stop is not converged at
that threshold. The centered combined spectrum has electron-hole symmetry to
about 6.84e-14 eV in this audited case. A staggered initialization reaches a
different state with about 0.00715 eV/cell lower mean-field energy and maximum
band change 0.03999 eV. That alternative was audited but not made the default.
No global ground-state search or exact comparison to a digital colleague
reference was completed.

The third-hopping example t=(-2.7,0,-0.27), U=3.24, 37 k points and 1e-6
threshold converges in 411 of 1000 allowed steps, residual 9.9207429e-7;
four bands per spin remain in -0.5/+0.5 eV. **Open:** its current shell selector
omits eight candidates at 2.933–2.939 angstrom, retaining 108 third-shell bonds
rather than the separate geometric cluster's 116. This construction was not
changed after the user narrowed the primary comparison to nearest neighbors.
Also, X-G-X currently means +0.5 -> 0 -> +0.5; audited real collinear energies
obey E(k)=E(-k), but that equivalence must not be assumed for future complex
hopping or symmetry-breaking models.

Wannierization treats each spin block independently and retains the converged
Hubbard field as a **fixed one-body Hamiltonian**. The original atomic U is not
an interaction parameter for the new Wannier centers; a projected interaction
would need a separate physical derivation. PythTB supplies projection,
disentanglement and maximal localization; the app forms projected H_R and
reconstructs its reduced Hamiltonian, rather than fitting bands or substituting
eigenvalue interpolation for Hamiltonian interpolation. Native orbital phases
are kept consistent with H_R, so overlays and exports share a gauge.

The nearest-neighbor four-orbital-per-spin, 61-point validation reconstructs
independent-k bands to at most 1.71e-13 eV; a 0.03 eV hopping cutoff gives maximum
error 0.0125006 eV. Onsites are preserved and Hermitian partners truncated
together. Localization requires both spread and gradient convergence (defaults
1e-8 and 0.01, step size 1, up to 20000 iterations); the tested reference needed
thousands of iterations. Band agreement alone is insufficient.

**PythTB 2.0.2 limitation:** its energy-window disentanglement implementation
assumes two k axes. The app uses the native band-index route when candidate
membership is fixed; a fully frozen N-band subspace is projected directly.
Varying 1D outer/frozen-window membership raises an explicit error. Do not
claim general variable-membership disentanglement or silently alter the library.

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

- PythTB: resolve third-shell membership and explicit X-G-X path semantics;
  investigate magnetic-state selection only with user-approved physics, and
  obtain digital reference data before claiming reproduction of the colleague.

- Validate QE noncollinear and SOC workflows before adding UI claims.
- Define pristine-reference charge and magnetic-state controls for defect
  unfolding.
- Extend production tests for spin-polarized skew-cell STM and mixed tips.
- Add focused regression tests for unequal up/down MO counts and projection
  serialization.

## Update History

- **2026-10-14:** Cross-linked native RKS/UKS multi-step gap parsing, distinct
  H3 spin-channel validation and unchanged trajectory/eigenvalue-history
  conventions. This parser validation does not complete spin-polarized STM
  or alter the shared PDOS energy-reference policy.

- **2026-09-30:** Corrected the overbroad July degeneracy claim; recorded signed
  hoppings, common U/2 display reference, exact spin-block handling, MFH audit,
  alternate magnetic state and unresolved third-shell/path issues. Added native
  PythTB Wannier validation, fixed-field interaction semantics and explicit
  1D disentanglement limits; cross-linked current app delivery/storage design.

- **2026-09-29:** Recorded the AQE 5 XPS builder regression for
  `tot_magnetization` without `starting_magnetization`, while keeping the
  nonmagnetic end-to-end QE-app run distinct from spin validation.

- **2026-09-02:** Added the cross-link to the distinct Julia/ITensor quantum
  spin-chain workflow topic; do not conflate it with collinear
  electronic-structure spin channels.

- **2026-07-30:** Initial cross-topic import from QE, CP2K unfolding, and SPM
  development work.
- **2026-07-30:** Added PythTB prototype spin-balance notes and separate
  up/down occupation filling instead of plotting-time collapse. **Superseded
  generalization:** the original assertion of guaranteed degeneracy without
  SOC/external field was corrected in the September 30 section above.
- **2026-07-30:** Added the shared CP2K spin-channel PDOS/orbital energy-reference
  rule and its legacy fallback.
