# ITensor Spin Chains and Adaptive Spectra

- **Status:** Corrected CPU workflow and adaptive restart path validated for L=11; larger production and GPU work remain open
- **Last updated:** 2026-09-02
- **Last verified:** 2026-09-02
- **Related topics:** [platform and repositories](aiida-aiidalab-platform.md), [spin-polarized systems](spin-polarized-systems.md)

This topic covers Julia/ITensor quantum spin-chain simulations, their Daint CPU
optimization, and their AiiDA orchestration. It is distinct from the
electronic-structure spin-channel behavior indexed in
[spin-polarized systems](spin-polarized-systems.md).

## Verified Current State

- The private repository is
  [nanotech-empa/aiida-itensor-spin](https://github.com/nanotech-empa/aiida-itensor-spin),
  explicitly credited as an adaptation of Gonçalo Catarina's code
  ([@GCatarina](https://github.com/GCatarina)).
- Branch feature/derive-spectral-task-count, commit e5a7558, contains the
  validated CalcJobs, parsers, resource-planning CalcFunction, WorkChains,
  Daint wrappers, L=11 results, tests, and documentation.
- The 2026-09-02 experimental Daint deployment is isolated at
  /capstor/scratch/cscs/cpi/goncalo/parallel/aiida_spin_engine_v4 with AiiDA
  code labels itensor-spin-gs-0.3.0-v4@daint.alps_lp83 and
  itensor-spin-segment-0.3.0-v4@daint.alps_lp83. Treat these paths and code
  registrations as mutable deployment state and re-verify them before reuse.
- The public entry point is one SpinChainWorkChain. It computes the ground
  state once, retrieves it as SinglefileData, derives the spectral task count
  and resource plan through a provenance-recorded CalcFunction, runs sequential
  checkpointed spectral CalcJobs, and stores compact final results.
- Recurrence checkpoints and task files remain on Daint as immutable
  RemoteData passed from one CalcJob to the next. A continuation never edits
  or discards the preceding remote folder.

## Scientific Correction

The corrected Chebyshev convention is chebyshev-2n-minus-1-v2: N stored vectors
determine 2N-1 moments, from mu_0 through mu_(2N-2). Gonçalo confirmed that the
former allocation of 2N moment slots left the final value as an untouched zero
and that this did not affect the preceding results. New code writes and
validates an explicit format/convention; legacy outputs are not scientific
references for the corrected workflow.

The retained corrected L=11 case uses length 11, impurity site 6, J=18.4 meV,
Jp=16.7 meV, T=4 K, an energy range of 0-100 meV, and 2 meV smearing. One
ground state produces 11 sites x 3 channels = 33 spectral tasks. The independent
corrected full-vector and checkpointed streaming implementations agree to a
maximum absolute difference of about 9.05e-14.

## Adaptive Resource and Restart Semantics

- User resource inputs are ceilings: max_nodes, max_processes_per_node, and
  max_threads_per_process, plus partition, Slurm walltime, and the internal
  graceful-stop time.
- The task count and tasks per process are derived after the GS; they are not
  user inputs. The CalcFunction also consumes the previous parsed status on a
  continuation and reports why it selected the next layout.
- The current CPU policy caps the actual selection at two Julia threads per
  process, even when the user permits more, based on the validated L=23 CPU
  scaling tests. Revisit this only with new benchmark evidence.
- If tasks outnumber available workers, every task is assigned immediately and
  workers receive static sequential lists. For example, 1000 tasks with a
  900-worker ceiling gives 100 workers two tasks and 800 workers one task. This
  is not an insufficient-resource error.
- A new Slurm allocation is not launched concurrently when individual workers
  finish. The WorkChain waits for the current segment to complete or checkpoint,
  validates progress, and then repacks all remaining tasks into the next
  allocation. A dynamic shared task queue is a possible future optimization.
- max_segments, max_node_hours, and max_stalled_segments are safety controls,
  not physics inputs. Reaching one preserves the last remote checkpoint and
  returns a controlled nonzero exit status; hard CalcJob errors stop rather
  than trigger blind resubmission.

## AiiDA Validation

The definitive automatic-continuation acceptance run is top-level WorkChain
UUID 52da05d2-7c91-4332-a40d-e1ade9787b98, completed on 2026-09-02 with exit
status 0. The GS was computed once. With a six-minute Slurm limit and a
four-minute internal stop, the first spectral segment completed 29/33 tasks and
3100/3300 recurrence units using 2 nodes x 6 processes/node x 2 threads/process.
The WorkChain then called the resource-planning CalcFunction, reduced the second
allocation to 1 node x 4 processes/node x 2 threads/process, and completed the
remaining four tasks. The final 2,750-row spectrum matches the retained
corrected L=11 streaming reference exactly. Repository validation reported 14
tests passing, clean Ruff checks, clean byte compilation, and no broken Python
requirements.

## Failures and Superseded Approaches

- **Superseded:** Earlier manually orchestrated L=101 runs and their scientific
  outputs predate the corrected moment convention. Keep only their operational
  lessons; do not use them as scientific references.
- A 75-node L=101 continuation was launched without first proving that one
  missing task could advance from the preserved state. It consumed substantial
  resources without recording useful progress. For large continuations, first
  validate a representative single task and its checkpoint, then scale only the
  verified missing set.
- Controlled L=11 WorkChain UUID
  4bcc1c9f-40ac-4081-a888-75b2098b9472 used five-minute Slurm segments,
  three-minute internal stops, and max_segments=4. It stopped safely after
  18/33 tasks and 1957/3300 recurrence units because the segment ceiling was
  reached. No checkpoint was lost, but the chunks were too short: startup,
  state reload, and checkpoint overhead dominated the later segments. This is
  safety-limit evidence, not a successful end-to-end result.
- A deployment missing segment_progress.jl allowed remote numerical work to
  finish but prevented status generation. Experimental engines must use an
  isolated versioned directory, include every runtime helper, and be verified
  with a deployment checksum before code registration.
- Mechanical parser changes once made the GS parser read the spectral
  resource_plan input. Process-contract regression tests now verify the exact
  input namespace consumed by each parser.

## Physics Inputs and Scope

The WorkChain currently exposes chain length, impurity_site, and random seed;
threading and resource values are numerical controls. The working-case
couplings, temperature, frequency range, smearing, and DMRG/Chebyshev controls
remain fixed until Gonçalo reviews which are physically sound user inputs and
which should remain expert numerical settings.

CPU execution is the supported baseline. GPU development was postponed until
autumn; no GPU performance or correctness claim should be made from the early
experiments. The implementation must remain valid for general odd lengths such
as L=11, 17, 23, 51, and 101 rather than special-casing one benchmark.

## Open Follow-Ups

- Ask Gonçalo to review the corrected L=11 spectrum, moment convention, and the
  proposed separation between physics and expert numerical inputs.
- Test the complete workflow at L=51 before returning to L=101 production.
- For large cases, choose user ceilings and let the CalcFunction derive actual
  workers and subsequent reduced allocations; select generous internal segment
  lengths so startup and checkpoint overhead are negligible.
- Benchmark checkpoint cadence and consider a dynamic task queue or timing-aware
  assignment to reduce tail imbalance.
- Resume GPU work only with an ITensor/CUDA design that demonstrably moves the
  dominant tensor contractions to GPU and validates Float64 correctness against
  the CPU reference.
- Build the AiiDAlab submission and result viewer only after the AiiDA workflow
  and physical input contract are accepted.

## Durable References

- Private repository: https://github.com/nanotech-empa/aiida-itensor-spin
- Validated workflow commit: e5a7558
- Corrected L=11 evidence: results/L11/ in that repository
- Successful automatic-continuation WorkChain UUID:
  52da05d2-7c91-4332-a40d-e1ade9787b98

## Update History

- **2026-09-02:** Created the dedicated spin-chain topic; recorded the corrected
  Chebyshev convention, private repository, adaptive AiiDA design, successful
  two-segment L=11 validation, resource semantics, failed short-segment and
  legacy large-run lessons, and open physics/performance work.
