# Spin-Polarized Systems

- **Status:** Accepted modern spin/optical/DMRG routes preserved; integrated mode candidate actualGUI passed with explicit external release and standard mass-table followup.
- **Last updated:** 2026-12-24
- **Campaign verification:** 2026-11-14 for the current source/PR/release inventory and recorded November11–14 acceptance. Historical native/GUI evidence keeps its own source fingerprint; this memory update runs no scientific acceptance.
- **ORCA continuation:** November 7–10 CASSCF/SA, GUI spin checks and noncontiguous QRO/restricted qualification; Git/runtime status rechecked November 11. The older prototype's missing-CASSCF statement is superseded below.
- **CP2K XPS verification:** 2026-11-11 for neutral-doublet/removal-channel bookkeeping, numbered-kind guesses and one accepted beta half-hole CoPc C1s state. Other molecular states and SOC/multiplet physics are not validated by that pilot.
- **Current verification:** 2026-11-04 for the scoped source/PR/release continuation below; numerical and browser evidence retain their own dated source and limits.
- **Last verified:** 2026-10-18 for the frozen-geometry pentacene singlet/doublet pipeline and weighted-map checks; 2026-10-16 for the ORCA Dyson prototype conventions, local integration tests and published app heads; 2026-10-14 for the CP2K gap-parser spin channels and trajectory contract; 2026-09-30 for the PythTB app conventions and committed validation evidence; 2026-09-29 for the XPS builder regression; 2026-07-30 for the other electronic-structure paths
- **Related topics:** [QE unfolding](qe-banduppy-unfolding.md), [CP2K unfolding](cp2k-unfolding-sparse-overlap.md), [CP2K SPM](cp2k-spm-skew-cells.md), [ITensor spin chains](itensor-spin-chains.md)

This is a cross-cutting index. Detailed implementation belongs in the relevant
scientific topic and repository.

Quantum spin-chain calculations implemented with Julia/ITensor are a distinct
many-body topic rather than an extension of the electronic-structure spin
channels indexed here. Their physics, checkpointing, and Daint orchestration
are recorded in [ITensor spin chains](itensor-spin-chains.md).

## December 24 SIESTA starting moments and projections

**Verified 2026-12-24** against the [workbench tests](https://github.com/nanotech-empa/aiidalab-empa-siesta/blob/f0ea76b92e26958f9ea3e04ca9e59d5945f22b65/tests/test_runtime.py)
and [native reference files](https://github.com/nanotech-empa/aiidalab-empa-siesta/blob/f0ea76b92e26958f9ea3e04ca9e59d5945f22b65/tests/fixtures/pdos/README.md).
See the [platform handoff](aiida-aiidalab-platform.md#december-24-siesta-workbench-and-recovery)
for source revisions, recovery and reuse of the final electronic state.

For collinear **Spin Polarized** calculations, assign signed moments in μB
to one-based unit-cell sites. With explicit assignments the other sites start
at zero. **Use SIESTA defaults** removes the block. The form also omits it
when spin is off. A structure change invalidates prior assignments. Reload
the initial NEB replica before setting site values. The same electronic
settings apply to both optional endpoint relaxations and the band.

The AiiDA dictionary key is `%block DMInitSpin` because attribute keys cannot
contain dots. SIESTA accepts this spelling of `DM.InitSpin`. The FDF regression
checks opposite moments on two sites and removal of one assignment. These
are initial guesses. Check the converged spin populations separately.

The December controls compared unpolarized and collinear HSX projections
against SIESTA 5.4.2 for the same Hamiltonian. With sisl 0.20 the PDOS
agreed within 5 × 10⁻¹⁰ states/eV per orbital across 52 orbitals and 351
energies. Spin-resolved band energies and site weights matched the native
`fat` files at their printed precision (0.0001 eV and 0.00001 respectively).
These controls cover the projection implementation. Noncollinear and
spin-orbit cases require separate validation.

## December 24 A2 spin and Dyson benchmarks

**Verified 2026-12-24** against the campaign receipts, completed AiiDA
outputs and a fresh audit of the five nested diagonalizations. Start with
`A2_LIVE_MEMORY.md` at the root of the private quantum-orbitals research
workspace. It links the local numerical records, including the proposal
evidence and negative results. This entry updates the [December 2 snapshot](#december-2-neutral-a2-phoenix-sampling-and-the-fixed-space-check).
The [platform handoff](aiida-aiidalab-platform.md#december-24-a2-execution-and-app-handoff)
covers execution, validation and the future app.

### Which calculation is being compared

- The neutral fixed-orbital CAS(32,32) retains the original fourteen active
  orbitals. The neutral spin sectors share one ORCA integral export and
  orbital order. Different occupation counts restrict the same Hamiltonian.
  Changing the initial charge for the second spectrum changes the orbital
  reference. Preserve the complete orbital map, phases, integrals and core
  constant for each panel. AVAS remains a reviewed option for future work.
- At zero spin projection, identify singlet and triplet roots by total spin.
  Equal alpha and beta counts allow both. Unit projection excludes the
  singlet and can contain higher spin. Separately selected spaces may yield
  different approximations to the same multiplet. Exchange of alpha and
  beta flips the projection. To reuse the other sector's spatial occupations,
  regenerate every legal spin assignment in the target sector and solve
  again. Never transfer amplitudes between spin sectors by relabeling bits.
- The independent Block2 triplet completed. Its earlier provisional sweep
  is superseded. Use the Block2 singlet at bond dimension 2048 as the
  common energy zero. Quote energies in meV and compute triplet minus
  singlet before rounding. Sweep stability, convergence with bond
  dimension and agreement between solvers are separate checks. The
  VibeMaquis and Block2 triplet gaps still differ at the same nominal
  bond dimension. Exa-DMRG showed direction dependence in the triplet
  endpoint. Resolve root identity, orbital ordering, initialization,
  spin conventions and comparable variational energies before assigning
  a physical gap. The fixed-space solver agreement below remains valid.
- The Dyson target is the two panels of the original reference spectrum.
  In the neutral panel combine singlet and triplet **intensities** with
  equal initial multiplet populations. Include the doublet channel from
  each and the quartet from the triplet, in both charge directions.
  The anion starts from its doublet and reaches singlets and triplets.
  Keep 24 final roots per sector. Truncating the reference poles to 20
  changes the spectrum. Reproducing the original small-space peaks
  validates the analysis convention only. The larger space still needs
  final states, signed transition amplitudes, spin factors and norm checks.
  Orbital maps alone do not establish Kondo screening.

### What was tried and what to test next

1. Separate hardware sampling, electron-number recovery, determinant
   selection, spin completion and diagonalization. Keep the raw outcomes.
   Record the policy and size at each step. A fixed determinant budget
   can hide the effect of more sampling. The two billion-scale recovery
   attempts named in the December 2 entry ended without usable spectra.
   Check solver output before scaling further.
2. Long, compressed and redesigned SqDRIFT families are distinct. Shorter
   circuits, more valid shots and more distinct configurations each
   measure different things. Keep the two-qubit count and both depth
   metrics separate. Record the circuit family, randomizations, shots
   per circuit and total shots for each spin projection.
3. One, two and eight starting determinants were already tested. Adding
   selected hardware configurations to a basis extracted from the singlet
   MPS alone can favor one spin. A separate paired comparison uses both
   MPS supports, with and without the selected hardware contribution.
   Verify the results of this pair before repeating it.
4. The latest neutral test started from recovered, spin-completed Phoenix
   configurations. Generate single and double substitutions from the
   largest CI coefficients in both spin roots. Rank new spatial occupations
   by the maximum absolute Hamiltonian coupling times the source coefficient.
   Restore all spin partners. Reoptimize the CI coefficients in each nested
   space, then repeat from previously unexpanded sources using updated
   coefficients. All five solves passed inclusion, spin, residual and
   variational checks. No DMRG coefficients entered this selection and
   no new hardware was used. This supersedes the restricted four-vector
   estimate. The remaining energy error is significant.
5. Equal-shot resampling of archived data favored more distinct circuits
   over deeper sampling of the same circuits for finding new relevant
   occupations. This does not establish an energy gain or equal device
   time. Compare classical expansion, the existing recipe and circuits
   aimed at still-missing occupations on the simulator. Give the classical
   branch the same references. Match the size of spin-complete spaces,
   count exclusive contributions and measure energy by spin. Keep DMRG
   for evaluation. Validate on independent seeds before deciding on
   further hardware. A2 is a development case.

**Evidence.** The AiiDA execution `85ff5378-7b7b-4f0b-8bd4-b237a8bfd1c8`
and its audited series identify the nested experiment. The local record
distinguishes the mixed DMRG bases from this Phoenix-derived sequence.
The scientific results remain research data. No conclusion about full-CAS
convergence, a resolved physical splitting or quantum advantage follows.

## December 2: neutral A2, Phoenix sampling and the fixed-space check

The earlier Kingston-only account is superseded for neutral A2 CAS(32,32).
The two Phoenix sectors used the same fixed ORCA Hamiltonian, 64 logical
qubits and 1,500 circuits each. Both originally used 2,000 shots/circuit.
Only the neutral M_S=0 sector repeated at 4,000 (six million shots, 256 s of
measured QPU usage). Results were retrieved from the same provider job after
a local monitoring interruption. The four charged acquisitions for Dyson
transitions from the neutral also returned 12 million shots in total. Sampling
alone does not produce charged-state CI vectors, Dyson maps or Kondo spectra.
Dyson transitions *from the anion* have a separate orbital reference.
AVAS was requested as a reviewed starting point for future active spaces;
the historical A2 space used QRO/symmetry and Löwdin character.

For E(triplet) − E(singlet), track the actual Hamiltonian, determinant list and
spin sector. The December 2 Daint reference process
`fccf918d-dd93-4e30-9a6b-bd75399e619c` reused the same 3,999,951
spin-completed determinants. Redistributing them across four GPUs reproduced
all four roots and spin assignments. The lowest singlet and triplet had
residuals below 10⁻¹¹ Ha and gave **−577.38 meV in that space**. This validates
the implementation at fixed basis; it does not establish the physical gap.
The two disjoint 2,000-shot halves separately gave about −387 and −477 meV
under the same approximate four-million determinant budget. Recovery, basis
selection and spin completion are classical postprocessing steps.

The independent Tigu DMRG singlet on the same Hamiltonian reached sweep
convergence at M=2048, −4587.9175226777 Ha. At the December 2 05:43 UTC
receipt, the triplet's last completed sweep (20) gave a **provisional
+18.42 meV** gap. Sweep convergence at one bond dimension is distinct from
convergence in M. The observed/recovered full spin closures for M_S=0 were
327,802,522 and 4,518,469,173 determinants; for M_S=1 they were 193,483,850
and 2,892,365,470. The receipt had no resulting energies for these four
cases. Before using a new gap, read the completed outputs; the two recovered
cases are `bb16e04d-b3ee-4055-aac0-447f305f4688` and
`4d8df123-014d-405e-a2a3-96ea17c93e16`. No new hardware acquisition was
needed for those closures. Evidence: private quantum workspace
`a2n-phoenix-ms0-4000-preflight-20261130/full-closures/`,
`campaign-status.json` and `status-20261202T0543Z.json`. The Hamiltonian
SHA-256 begins `03bbc1550af5`, reference configuration hash `788b987336df`.

For the separate small CAS(14,14) reference, the imported-orbital replica
gave +3.171 meV vs +3.172 meV in the common-orbital reference despite an
approximately 30.7 meV shift in absolute energies. Do not compare those
absolute energies with the CAS(32,32) selected-space gap. Research prototypes
and desired orbital-selection/provider-recovery features remain separate
from the released ORCA app's stored CASCI/SQD comparison.

## November 12–14: accepted modern spin routes and mode-candidate boundary

The modern campaign retained the complete homogeneous ORCA/Model DMRG and
agreed ideal-simulator/QPU-related interfaces while deferring older paused
research experiments. Missing historical process entry points did not authorize
restoring old workers. See the platform closure for exact current sources.

Actual ORCA L00–L21 plus noncontiguous-CAS pilot GUI/native evidence covers
selected-state and state-averaged CASSCF, explicit normalized root weights and
independent frozen readbacks, energy-only correlation corrections, separate
singlet/triplet optical families, CASCI sector source identity, Dyson CG/spin
conventions, Kondo channel normalization and ideal-simulator/full-reference spin
pairing. Sampled-space spin contamination/support warnings remain scoped to that
approximate space; a successful full reference is separate. No silent energy
alignment, normalization or solver/tolerance fallback was introduced.

The L16 default full-TDDFT triplet request failed the native residual criterion
and exposed no accepted spectrum. After the user explicitly authorized exactly
ETol 1e-12/RTol 2.5e-7, retry
`6a7cffe9-3609-4bf9-a4c3-de50baea1134` completed both families and preserved the
failed entry. Singlet/triplet residuals were 1.35881e-7/1.3187e-8; triplet NTOs
were honestly labelled unqualified rather than fabricated. This was not an
automatic retry. Those disposable ORCA campaign records were subsequently
user-deleted; UUIDs now identify retired evidence, not live reopen targets.

### Vibrational mode participation: tested candidate, missing official release

The explicitly selected candidate is
`817071ae8ef31328294d3e4f4e41e20fdfed21bc`, combining the reviewed#189 feature
with already-merged #194 setup changes. **Upstream #192 is also already merged**;
official 1.3.2/current upstream line omits the mode-participation feature. Do not
silently replace the approved candidate, merge/revert 192 or invent a future
minimum version. Carlo coordinates the needed official feature release/review.
The original 13 C1/C2 real AiiDA→Phonopy kind-conversion tests and Andrés's answer
remain evidence, not missing work to restart without a source concern.

Integrated real GUI used the existing 74atom C58H16 dataset, parent
`3982d3ab-2506-4a67-a7ac-544c82d9e825`, vibration result
`507799ac-0589-4b3a-82c8-b096bbb79479`. C1 maps to atom 56 and C2 to atom 55.
Actual phononDOS/Raman/IR selected/complement/all/empty/numeric-index guards,
separate polarized/depolarized Raman, browser JSON/Plotly arrays and fresh
reopen passed. Participation uses mass-weighted displacements before Lorentzian
broadening; complementary curves recover the full spectrum. No new phonon job
or modification of stored masses was made. Exact-degenerate blocks were not
present in this dataset; previous unit evidence remains distinct. NAC/all
polarization geometries and forceconstant convergence were not requalified by
viewing. Canonical phonopy@localhost registration used the existing 3.5.1 binary,
was idempotent and did not install/downgrade numerical packages.

An existing Si dataset exposed ASE 28.085 versus Phonopy 28.0855 mass tables.
This ordinary table difference is a **real usability defect**, not intrinsically
invalid physics. [Upstream 196](https://github.com/aiidalab/aiidalab-qe-vibroscopy/pull/196),
head `29cf1140dd78b4f9965e9799d3638d695c77e175`, proposes relative 0.1% mapping
tolerance and stored Phonopy masses for participation. On November 14 it was
open/unreviewed and **not installed** in this candidate. Its author-reported 38
tests/Safari check belong to that PR, not this campaign's current GUI proof.
Required upstream review, candidate reconciliation and official-release decision
remain before adopting that fix; do not relax isotope/mapping guards silently.


## November 7–10: CASSCF weights and prepared-orbital identity

State-specific and state-averaged CASSCF are implemented and merged via
[ORCA #39](https://github.com/nanotech-empa/aiidalab-orca/pull/39). An SA
objective may include several multiplicities at one charge/geometry; each
individual CI state retains its spin identity. Empty GUI weights mean equal
weights per individual state, not per row. L11 verified three doublets plus
one quartet at 0.25 each. These are orbital-optimization weights, **not**
thermal populations, CG factors, coherent mixing amplitudes or spectral weights.
Native block/root identities and all frozen readback energies are checked;
normal termination or energy-only convergence does not qualify a reference.

L08 preserves the existing Dyson highest-M_S/unpolarized conventions and
ΔS=±1/2 rule. Changing the display convention does not move poles or apply
component strength twice. Correlation corrections from MP2/NEVPT2/CASPT2
are energy-only results; they do not supply corrected Dyson/Kondo vectors.
L16 verifies separate singlet/triplet TDDFT family-local roots and residuals;
triplet NTO previews remain unqualified, and native full-TDDFT NTO weights
above one are not silently normalized.

Noncontiguous QRO/restricted selections now prepare a separate shared reference.
An omitted partially occupied source orbital is rejected; all charge/spin
sectors must use the same prepared identity. Allyl's new neutral and cation
sectors and independent full-Hamiltonian vectors pass; their model differs
from the original contiguous CAS. Formaldehyde π/π* CASSCF after packing also
passes, with starting mapping retained only as history after optimization.
This does not qualify independently optimized-charge Dyson overlaps or new
noncontiguous Dyson/Kondo calculations. Numerical evidence, UUIDs, precise
source limits, preservation and PR70's draft state belong in the
[current platform handoff](aiida-aiidalab-platform.md#november-710-orca-gui-acceptance-and-noncontiguous-cas).
ORCA XPS remains paused separately from CP2K XPS.

## ORCA CASCI and Dyson spin factors

**October 16 prototype, pending deeper scientific tests.** The app computes
fixed-geometry, shared-spatial-orbital CASCI sectors at N and N+/-1, then
single-electron Dyson transitions. The user confirmed the spin selection rule
Delta S = +/-1/2. QRO/UNO inspection precedes active-space selection.
CASSCF was not implemented at that date (superseded by the November 7–10
continuation above). The exact app/companion PR stack and validation are
recorded in the
[platform handoff](aiida-aiidalab-platform.md#orca-electronic-structure-and-dyson-prototype-october-16-2026).

Two displayed conventions are supported: the stored highest-M_S component,
and an unpolarized initial multiplet averaged over its spin projections with
final electron/spin projections summed. For initial multiplicity m_i, the
prototype's conversion from stored component strength Z is F=(m_i+1)/m_i for
the higher final multiplicity, F=1 for the lower. Thus singlet-to-doublet has
factor 2, doublet-to-singlet 1, doublet-to-triplet 1.5. Unpolarized displayed
weight is W=Z*F; highest-M_S weight is W=Z. The factors derive from squared
Clebsch-Gordan coefficients and projection sums/average; they are not signed
individual CG amplitudes. The source component strength is retained so repeated
convention changes do not apply the factor twice. No SOC, spin-polarized-tip
model or thermal initial-state ensemble is implemented.

Removal poles use E_i(N)-E_f(N-1); addition poles use E_f(N+1)-E_i(N). A common
state-energy zero cancels in these differences; the rigid spectral offset is
separate and is not automatic substrate Fermi-level alignment. Charge +1
means removal, charge -1 addition. Root 0 is the lowest computed state within
its charge/spin sector, root 1 the next, not an orbital index. Large negative
Hartree values are total electronic energies; transition differences are the
plotted eV quantities.

The Lorentzian convention is eta/((omega-pole)^2+eta^2), with eta the HWHM and
integrated area pi*W. Dyson amplitudes already carry their component strength:
do not multiply by Z a second time when squaring or blending. Incoherent
transition intensities are weighted/summed; do not coherently sum amplitudes
of distinct final states. Only computed final states contribute.

An apparent spectrum/diagram mismatch was traced to the overview grouping
nearby levels into an averaged visual bar and different color semantics, not
inconsistent underlying energies. The linked Dyson view uses exact UUID/root
endpoints, initial-state energy zero and a separate weight color scale. Dark
computed transitions remain selectable in black. Both the raw strength and
CG multiplet conversion factor appear in its readout. The
[October 18 pentacene continuation](aiida-aiidalab-platform.md#october-18-pentacene-casci-dyson-and-maps)
subsequently validated one neutral singlet and four doublet roots in each
charged sector, eight Dyson poles, full/reduced cubes, constant-height maps
and a spectral-window blend. Every printed CI norm exceeded 0.99999990;
full-grid norms matched AO strengths within 8.64e-5 relative error. The blend
matched the window-weighted sum of individual maps at stored precision,
without an extra multiplication by Z. Broader spin-sector/sum-rule audits
and quantitative publication matching remain open; these pipeline checks
do not establish quantitative STM validity. The
[optimized-reference correction](aiida-aiidalab-platform.md#october-18-optimized-neutral-reference-correction)
then repeated the same sectors after neutral geometry relaxation. Frontier
natural occupations improved from 1.693/0.307 to 1.789/0.213 (paper 1.77/0.24);
lowest component strengths changed from 0.786/0.789 to 0.831/0.836. Remaining
input/strength-normalization differences are still open; charged geometries
were kept fixed at the optimized neutral geometry.

The [October 18 results reorganization](aiida-aiidalab-platform.md#october-18-independent-irraman-and-results-navigation)
keeps ordinary DFT orbital/spin-density analysis, CASCI, optional Dyson and
vibrations independently accessible. CASCI state energies can be inspected
without constructing a Dyson viewer; QRO/UNO window selection and exact
state/spectrum/map links remain connected. This changes presentation and
viewer lifetime, not the spin factors, selection rule or intensity convention.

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

## CP2K core-hole spin channels, November 2026

The November 7–11 Surfaces prototype uses constrained collinear DFT with separate
reference multiplicities and alpha/beta removal channels, as requested. Initial
per-kind magnetizations are SCF guesses, not measured final local moments.
Numbered kinds such as C/C1/C2 remain distinct; an AE target's generated kind
inherits the original guess and retains its original atom index.

For the accepted CoPc atom-1 mixed AE/PP model, the neutral doublet has
Nalpha/Nbeta = 102/101. Full alpha removal requests 101/101; full beta removal
102/100. Half alpha removal requests 101.5/101; half beta removal 102/100.5.
The fractional half-hole determinants must not be assigned an integer physical
multiplicity. Nor are the integer-population constrained determinants a
spin-adapted multiplet calculation. SOC and multiplet structure are omitted.

The beta Slater C1s pilot passed native convergence/target/occupation/charge
checks. Alpha pilots and the beta full-hole state failed; do not infer all
channels are validated from the one successful state, or equate one failed
campaign status with rejection of an accepted partial result. Scalar Co2p
would require three separately checked orbital states and remains experimental.
The method, numerical settings, UUID evidence, published-versus-local source
boundary and current follow-ups are owned by the
[CP2K XPS platform handoff](aiida-aiidalab-platform.md#cp2k-molecular-xps-and-surfaces-handoff-november-2026).
These AE removal counts do not replace the distinct QE core-hole-PP convention
in the historical section below.

## CoPc XPS historical spin conventions, October 25

**Recovered November 6 from an unpublished October 25 handoff.** These are the
conventions/limitations recorded for that calculation, not a current validation
of the later core-relaxation experiments. Process identities and resource scope
are in [the recovered platform handoff](aiida-aiidalab-platform.md#copc-xps-historical-handoff-recovered-november-6).

The completed magnetic QE host used `nspin=2`, fixed occupations and
`tot_magnetization=1`, without injecting `starting_magnetization`. Core-hole
pseudopotentials plus charge +1 preserve the explicit valence-electron count;
this is not ORCA's all-electron alpha/beta removal spin branching. Its scalar-
relativistic Co line does not resolve the corresponding SOC multiplets.

Retain app-calibrated and uncalibrated binding energies separately. The dated
carbon setup used a 339.79 eV atomic correction including a -6.2 eV empirical
shift; removing that empirical shift adds 6.2 eV. This is a saved-setup convention,
not a universal correction or an experimental Au(111) energy-reference choice.
Use a consistent site reference within each method for chemical shifts.

The then-accepted ORCA C1 branches were broken-symmetry alpha removal and
high-spin triplet beta removal. A Yamaguchi singlet estimate is an energy
projection, not a spin-pure wavefunction or validated spectral intensity; the
failed C14 pilot supplied no accepted binding energy. The Co model then used
RAS-CI(16,10), 376 triplets and 316 singlets, SOMF SOC and a bound 1s-to-2p
core-transition intensity approximation, not continuum photoionization. It was
conditional on the chosen neutral doublet reference: its small valence
SA-CASSCF(9,6) placed a quartet 0.4891 eV lower. Do not turn that model into a
claim that the doublet is the established multireference ground state, or use
its old absolute core energies as an improved relaxed-core prediction.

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
- **Corrected by the user's November 1 decision / merged Surfaces #288:** use
  the highest HOMO and actual lowest LUMO across spins. With complete,
  nonoverlapping frontiers use their midpoint. If they overlap, flag no positive
  global frontier gap and use the highest HOMO. Do not skip a lower LUMO to
  manufacture a positive gap; the former first-LUMO-above-HOMO policy is superseded.
- Missing unoccupied states mean an unavailable gap, not a computed zero gap.
  Keep signed frontier separation distinct from CP2K's printed channel gaps.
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

## ORCA UI follow-ups implemented, 2026-11-03

The user explicitly brought both deferred UI requests forward during the
phenalenyl exercise. [ORCA PR #32](https://github.com/nanotech-empa/aiidalab-orca/pull/32),
head `f45c09ea39dab60e84380b177af027632ae3b27a`, removes the displayed automatic-
multiplicity checkbox. The multiplicity is always editable; initial defaults
use the lowest allowed value, explicit/copied choices survive edits, and help
lists allowed values bounded by electron count (two electrons: 1 and 3 only).
Parity/capacity checks and the distinction from physical ground-state spin remain.
Minimal nonvisual default bookkeeping retains the existing assistant snapshot API.
Geometry/SCF and CASCI memory controls now display GiB, preserving saved integer
MiB backend budgets: 2048 MiB appears as 2 GiB. Other prototype resource controls
were not migrated in this change.

The same live activation brings in the existing peak finder from
[ORCA PR #28](https://github.com/nanotech-empa/aiidalab-orca/pull/28), head
`becaedb0a89ae274578c571582c2ea72bca03c65`. Editable prominence/height defaults
are 5%/30%; selected sampled energies are retained exactly for map review.
Spin options now use physical labels, with spin averaged/unpolarized the default.
Gonçalo's current neutral/negative-charge notebooks on tigu were re-read: their
spectra use population × spin factor × Dyson strength, while maps omit the extra
strength because it is already in the unnormalized orbital. The separate A2
numerical comparison remains postponed. The broader PR #28 mixture/complete-map
rollout is separate from this narrow live peak-finder activation.

Validation: 69 focused checks for #32, 45 for the spectrum changes, and 114 in the
combined preview; both PR CI runs pass. Read-only installed-runtime widget checks
confirm spin help, unit conversions, assistant snapshots and a saved 16-transition
Dyson spectrum with two detected maxima. No scientific jobs were submitted,
workers restarted or existing scientific nodes changed; live AiiDA configuration
checksum is unchanged. Both PRs remain drafts, not merged; browser interaction
and scientific submissions remain for the user's manual review.

## Open Follow-Ups

- PythTB: resolve third-shell membership and explicit X-G-X path semantics;
  investigate magnetic-state selection only with user-approved physics, and
  obtain digital reference data before claiming reproduction of the colleague.

- Validate QE noncollinear and SOC workflows before adding UI claims.
- Pristine-reference magnetism is now explicit in merged backend #208 / QE
  postprocess #5; broader noncollinear/SOC reference support remains unvalidated.
- Extend production tests for spin-polarized skew-cell STM and mixed tips.
- Add focused regression tests for unequal up/down MO counts and projection
  serialization.

## November 4: Dyson populations and quantum solver spin

The November 3 UI record above is a dated narrow activation. #28 has since
advanced to `fe98678c87bf89f3913352e8d510245dd181e00c`; the user manually exercised
phenalenyl CAS/Dyson peak maps and Kondo maps. Its complete-mixture component
remains draft, and the separate quantitative A2 comparison remains postponed.
Gonçalo confirmed that an earlier reference calculation applied Dyson strength
one extra time; agreement about this convention does not establish a new
numerical comparison or attribute Kondo calculations to him.

Use one notation: raw Dyson orbital D_t, component strength
`Z_t = integral |D_t(r)|² dr`, initial-state population p_i and spin-multiplet
factor F_t. Spectra sum `p_i F_t Z_t L(omega-omega_t)`; maps sum
`p_i F_t L(omega-omega_t) |P[D_t](r)|²`, where P is amplitude propagation.
Never multiply the latter by Z again. Initial populations (e.g. explicit 50/50)
are user assumptions, not values inferred from charge or Dyson norms. Preserve
actual transition energies; equal populations do not imply equal state energies.
Only computed transitions enter the complete sum, including Lorentzian tails;
different final-state amplitudes are combined incoherently.

Defaults agreed with Gonçalo's notebook: Lorentzian HWHM 0.1 eV, source plane
1.5 Å above atomic centre of mass, observation heights 6/8 Å, kappa=1.15 Å^-1,
zero padding and spin-averaged/unpolarized conversion. The editable plane
controls and saved settings take precedence over an initial default. Shared
absolute figure intensity remains the default; optional per-panel normalization
is display-only. Peak detection uses `scipy.signal.find_peaks`, exposed minimum
prominence 5% and height 30% of the visible total maximum. Preparing a peak
selects every required cube, preserves the exact sampled energy, navigates to
review and submits nothing. Kondo remains one initial multiplet with independent
normalized channel maps, not a population-weighted Dyson spectral mixture.

For [ORCA #36](https://github.com/nanotech-empa/aiidalab-orca/pull/36), charge and
minimum multiplicity specify electron counts and M_S, not a unique total spin.
Full and projected PySCF roots may include higher S; inspect S² and convergence.
The four-root and empty-spin restrictions were implementation limits, superseded
by resource-bounded roots and a selected Slater–Condon path for fully polarized
sectors. Tests compare both spin directions, vacuum, one electron and selected
matrix elements against independent full-CI contractions. The phenalenyl 12-root
check includes doublets and quartets and matches the full reference within
6e-14 Ha. The 299-app/28-worker CI and active immutable Code are recorded in the
[ORCA handoff](aiida-aiidalab-platform.md#november-4-orca-preview-and-quantum-assisted-energy-handoff).
These tests do not certify an incomplete projected space as full-CAS converged.

## Update History

- 2026-12-24 — Added [SIESTA site initialization and spin-resolved reference checks](#december-24-siesta-starting-moments-and-projections).

- 2026-12-24 — [A2 spin and Dyson benchmarks](#december-24-a2-spin-and-dyson-benchmarks) and the controls for the next sampling test.

- 2026-12-02 — [Neutral A2, Phoenix sampling and the fixed-space check](#december-2-neutral-a2-phoenix-sampling-and-the-fixed-space-check).

- **2026-11-14:** Accepted modern spin/optical/DMRG routes preserved; integrated mode candidate actualGUI passed with explicit external release and standard mass-table followup. Earlier dated science retains its original source identity; no test was rerun by this memory update.

- **2026-11-11:** Reconciled CASSCF/SA implementation, orbital-objective versus spectral weights, family-local optical spin roots, energy-only correlation limits and new prepared-reference identity checks; kept the separate CP2K update intact.
- **2026-11-11:** Recorded CP2K neutral/reference and full/half-hole spin populations, preservation of numbered-kind guesses, one accepted beta state and the remaining scalar/SOC/multiplet boundaries.


- **2026-11-06:** Recovered the missing historical October 25 CoPc QE/ORCA
  spin and calibration handoff. Kept its date/model limits separate from
  current core-relaxation research; no new numerical validation was performed.

- **2026-11-04:** Recorded agreed population/strength conventions, complete peak-map sums and the fixed-M_S/resource-bounded quantum solver; superseded the older overlap-reference and four-root restrictions.

- **2026-11-03:** Implemented and activated the two previously deferred ORCA UI
  requests after explicit user approval, and activated the agreed Dyson peak finder;
  recorded canonical draft PRs, unit/spin semantics and focused validation.

- **2026-10-18:** Cross-linked optimized pentacene results and independent
  analysis navigation. The existing spin conventions are unchanged; broader
  spin-sector and publication-normalization checks remain open.

- **2026-10-16:** Recorded the user-confirmed single-electron spin rule,
  highest-M_S/unpolarized conversion factors, signed pole-energy conventions,
  amplitude/intensity distinction and linked-view diagnosis. Cross-linked the
  exact ORCA draft stack and remaining deeper scientific validation.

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
