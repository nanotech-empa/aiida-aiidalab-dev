# Scientific Code Safety

Before changing scientific behavior, answer these questions explicitly:

1. Is the failing condition physically invalid, numerically unsupported, or merely a bad diagnostic?
2. Is the changed quantity used in the actual computation, or only printed/stored as metadata?
3. Could the patch let wrong physics proceed silently?
4. Should the code fail loudly, warn loudly, or continue?
5. What minimal test distinguishes the scientific issue from a software crash?

Ask the AI user before patching code that changes:

- FFT/interpolation/extrapolation math.
- Coordinate transforms, lattice metrics, or PBC handling.
- K-point generation, folding/unfolding maps, or symmetry assumptions.
- Electronic-structure inputs, pseudopotentials, occupations, spin treatment, or energy references.
- HPC wrapper behavior that affects runtime environment, MPI layout, or executable resolution.

Defensive guards are acceptable only when the guarded operation is non-essential. The message should identify the physical assumption that failed or may need checking.

## Reproduce the reference protocol before comparing

Read the paper's methods and available supporting information before choosing
benchmark inputs. Match the initial geometry preparation, functional, orbital
basis, active-orbital selection, spin convention and observable definition as
closely as the authorized environment permits. Record remaining differences
before submission; do not discover an avoidable omission only after interpreting
disagreement. A fixed-geometry vertical charging comparison normally means
optimizing the reference charge state first and holding that geometry fixed
for N and N±1. It does not justify using an idealized unoptimized molecule when
the reference paper optimized it. If an exact component is unavailable, run a
clearly labelled controlled approximation and explain what it tests.

## Constrained and core-hole SCF acceptance

Check the reference SCF and every requested constrained/core-hole state separately.
Scheduler exit zero and normal program termination do not certify all of them:
CP2K's XAS/TP loop can print an unconverged hole SCF and still terminate normally.
Accept energies only after native convergence, target/occupation, spin-population
and integrated-charge checks. A campaign can fail overall while retaining a
validated partial result; preserve those per-state acceptance decisions.

Qualify solver settings on a representative system before a large sweep. A
converged GPW/OT geometry does not validate a GAPW/diagonalization reference or
its core-hole loop. Compare numerical strategies at fixed geometry, kinds,
bases, electron/spin model and thresholds, recording the changes explicitly.
Do not infer SCF convergence from a stable printed core eigenvalue alone, or
silently relax tolerance/add valence smearing to turn a failure into success.
Basis/grid/AE-region convergence and energy-reference conventions remain
separate questions after a single solver pilot passes. The dated
[CP2K XPS case](../memory/topics/aiida-aiidalab-platform.md#cp2k-molecular-xps-and-surfaces-handoff-november-2026)
records the observed limits rather than a universal solver prescription.

## Native orbital roundtrips and active-space identity

An arbitrary MO selection can require a new packed spatial-orbital reference;
it is not permission to relax a downstream contiguous-window guard. Preserve
source/prepared permutations, occupied/active/virtual partitions and file
digests. Verify the full signed coefficient/overlap matrix, occupations,
geometry/basis and occupation-weighted density. Energy agreement or absolute
overlaps alone do not establish phase and orbital identity. After orbital
optimization, retain the starting permutation as history rather than claiming
it still describes the optimized orbitals. Keep independently prepared models
and their charge/spin sectors distinct.

Native JSON roundtrips may change finite floating-point representation while
preserving scientific data. Compare qualified numeric fields within the
already approved tolerance, with finite checks and exact type, structure,
ordering, integer and text identities. Do not broadly ignore unknown scientific
fields, increase tolerances, fit phases or repair arrays to make a roundtrip
pass. Recognized program metadata such as ORCA's `Citations` must survive the
roundtrip too. Before another native retry, exercise the complete verifier on
the existing failed pair and audit all remaining fields/matrices read-only.
Use minimal synthetic fixtures for public regressions; raw native outputs and
private calculation reports require their own publication authorization.

For an independent same-Hamiltonian comparator, verify integral ordering, spin
sector, additive constant exactly once, vector norms/spins and eigen-residuals.
Do not align energies by a fitted shift or compare a different active selection
as though it were merely a permutation of the old model. Reduced cube previews
are visual data; do not infer quantitative normalization from their coarse grid
or silently renormalize them.

## Reference comparisons and performance claims

For stochastic or truncation-based numerical codes, distinguish an independent
physics reproduction from an implementation equivalence test. Record whether
the runs share an initial state/GS checkpoint, random seed, physical inputs,
numerical controls and library versions. An unspecified reference seed is
unknown, not a measured explanation for a discrepancy. Matching a seed alone
need not reproduce the same state across environments.

Report quantitative differences with defined metrics: a relative L2 norm is
not a pointwise relative error, and matching sampled peak positions is not
proof of identical spectra. Do not reinterpret an internal truncation cutoff as
a guaranteed final-observable error bound. Preserve the reference, report
residual differences, and distinguish an agreed acceptance tolerance from a
post-hoc judgment of close agreement.

When benchmarking heterogeneous independent tasks, inspect the longest tasks
and their per-iteration costs before predicting speedup from worker counts.
State processes, threads per process, concurrent tasks, sequential assignments,
and whether idle workers can take more work. Separate scientific-kernel,
startup/load, checkpoint/collection, scheduler-allocation and workflow elapsed
times. Ensure timers cover equivalent operations; one implementation may
accumulate moments inside a recurrence while another times them separately.
A common CPU architecture is not the same as the same CPU model or machine.

## Graph spin models and fermionic Hubbard solvers

Keep graph drawing coordinates, physical site labels, interaction supports and
MPS ordering separate. Layout changes must not modify S/J/t/U/V or site identity.
Text and sketch input should compile to the same validated model; complete-model
exports must retain the Hamiltonian, coefficients, solver controls and ordering.
Use a restricted operator parser with Hermiticity and bounded-expansion checks,
not arbitrary Python or Julia evaluation.

- A spin site's physical dimension is `2S+1`, independent of its graph degree.
  Across an MPS cut, the absolute bond-dimension ceiling is
  `min(product(d_left), product(d_right))`; the actual Schmidt rank depends on
  the state and ordering. Four spin-1/2 sites have the same absolute maximum 4
  in every ordering, although a particular state's required ranks can differ.
  Counting crossing interactions is an ordering heuristic, not a rank formula.
- A bond cap bounds the variational representation; it does not guarantee that
  enough states were kept. Sweeps are a maximum optimization budget. Check
  energy/observable stability, truncation, cap saturation, residual/variance,
  and additional starts or larger caps where appropriate. A small residual
  identifies an eigenstate, not necessarily the ground state. ED ground-manifold
  averaging and one DMRG candidate are different result conventions.
- For Hubbard models, state the hopping sign and whether density interactions
  are shifted; count each undirected density pair once. Use native fermionic
  operators/Jordan-Wigner signs, including non-neighbor hopping. Spin matrices
  alone are not an interchangeable backend. Check dimer analytics, independent
  occupation-bit/full-fermion ED, and permutation invariance of energies and
  label-mapped correlations before claiming arbitrary-connectivity support.
- A lowest-Sz=1 minus lowest-Sz=0 energy difference is not automatically a
  triplet-singlet gap. Check convergence and total-spin expectations before
  assigning those states, and preserve a failed pilot as failed validation.
  Do not claim a paper reproduction from an unconverged low-cap calculation.
- Weighted span/cut scores from bounded BFS/DFS/local-swap searches are useful
  proposals. Validate practical benefit with converged DMRG timings and
  observables under matched settings; an improved graph score is not a proven
  entanglement reduction, exact optimal ordering, or runtime speedup.

While long production calculations are active, develop local model solvers with
an exact-version, checksum-verified Julia environment/source snapshot and owned,
bounded subprocesses. Julia's first-call compilation is separate from installing
Julia. Do not replace the installed AiiDA backend, upgrade shared packages or
restart the daemon merely to enable a local preview. A local ED/DMRG GUI test is
not qualification of a general-Hamiltonian production submission adapter.
