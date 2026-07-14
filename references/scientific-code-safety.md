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
