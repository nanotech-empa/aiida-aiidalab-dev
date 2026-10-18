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
