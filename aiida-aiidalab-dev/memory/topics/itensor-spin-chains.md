# ITensor Spin Chains and Adaptive Spectra

- **Status:** L11 automatic recovery validated; L23 completed with close reference agreement and a published review example; L101 Ritom continuation unfinished; controlled Mac comparison planned
- **Last updated:** 2026-09-17
- **Last verified:** 2026-09-17 for L23 results/publication, local AiiDA L101 state, Ritom Computer and recovery source; older evidence retains its dated scope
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
- The original workflow branch `feature/derive-spectral-task-count`, commit
  `e5a7558`, was merged into main through PR #1. Later recovery work is on
  `fix/scalable-segment-recovery`, commit `210f083`; it is not all on main.
  The L23 review example is published separately on
  `feature/l23-goncalo-validation`, commit
  `a950312bdfe80b454815e73d7a2f97ea808ad97c`, also not merged into main.
- **Historical deployment, superseded for the September 17 runs:** the
  2026-09-02 experimental Daint engine was isolated at
  /capstor/scratch/cscs/cpi/goncalo/parallel/aiida_spin_engine_v4 with AiiDA
  code labels itensor-spin-gs-0.3.0-v4@daint.alps_lp83 and
  itensor-spin-segment-0.3.0-v4@daint.alps_lp83. Treat these paths and code
  registrations as historical mutable state, not usable current paths. The
  Ritom continuation and isolated L23 deployment are described below.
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
  returns a controlled nonzero exit status. Recovery now also has a bounded
  `max_failed_segments` input; a retry must preserve parent state and validate
  progress, not blindly recompute completed work. A new standard spectral
  WorkChain can continue from supported `restart_folder`, GS, metadata and
  provenance-recorded initial resource-plan inputs after a budget stop.

## AiiDA Validation

The September 2 automatic-continuation acceptance run is top-level WorkChain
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

### Scalable recovery and explicit worker manifests (September 3–13)

Recovery commit `dd21c40` moved segment accounting to tiny atomic progress
sidecars instead of deserializing large MPS checkpoints. The motivating L101
accounting pass attempted to read roughly 379 GiB after its workers had stopped,
then hit walltime before writing final status. The replacement scanner processed
the preserved state in 43.6 s. It publishes initial status before launching
workers and accepts legacy checkpoints with conservative progress accounting.
L11 v5 WorkChain `b5a66148-7a0f-488b-b5ac-4583dc4fcacb` completed an automatic
continuation with a spectrum identical to the retained corrected reference.

Commit `71e09f2` packed partially occupied worker nodes densely; `5ea2fb7`
replaced modulo-based tail assignment with explicit per-worker task manifests.
Each unfinished task is assigned exactly once; completed tasks are imported,
and remaining recurrence units are used as a cost estimate. Equal recurrence
counts do not imply equal physical cost: bond dimensions and channel/site
dependence can still produce a substantial tail.

The v6 acceptance WorkChain `807871e1-aeb8-4d50-aaff-58b412528695` finished
successfully on September 13. Segment 1 completed 18/33 tasks; segment 2
distributed the 15 remaining tasks over 12 active workers and completed 33/33.
The final spectrum matched the corrected L11 reference exactly. This is an
automatic-continuation test, unlike the manually initiated standard L23
continuation after its deliberately one-segment budget below.

### L23 updated Gonçalo reference (September 17)

The supplied `/home/jovyan/updatespin` contains Gonçalo's updated full-vector
code and a compact L23 spectrum. Its corrected `2N-1` moments agree with the
convention already used by our streaming code. New iteration diagnostics were
present; optional high-energy projection routines also changed, but that
projection is inactive in this full-bandwidth test. Do not claim that every
upstream change has been incorporated or apply those changes to L101 silently.

The approved L23 case uses impurity site 12, J=18.4, JL=16.7, JR=51.1 meV,
DMRG cutoff 1e-8, **spectral cutoff 1e-6**, broadening 1.5 meV, omega_max=100
meV, T=4 K, DMRG energy tolerance 1e-5 and highest-energy tolerance 1e-3 meV.
One GS gives 23 sites x three channels = 69 tasks; 326 Chebyshev vectors
give 651 moments and the final grid has 333 frequencies.

The isolated test engine changed only GS fixed-reference input handling
(asymmetric impurity couplings and the spectral controls saved with the GS)
and the worker's separate spectral-cutoff lookup. It did not change the
production Python workflow, L101 engine, recurrence, checkpoint or collection
algorithm. Julia 1.12.6, ITensors 0.9.30 and ITensorMPS 0.4.1 were recorded.
Its local and remote roots are `updatespin_l23_validation_20260917` under
`/home/jovyan` and `/ritom/scratch/cscs/cpi/goncalo`, respectively. The exact
source and reference snapshot are now in the private scientific repository.

The initial cold preflight timed out during compilation; a warm-cache three-site
comparison using `-O0` matched all three channels exactly. The actual L23 jobs
used normal optimization. This small preflight is not proof of full L23 equality.

The standard full WorkChain `b77905ce-9474-446a-a7f7-bd5ceb4df292` computed
the GS once, then its resource calcfunction selected one node x 23 processes
x two block-sparse Julia threads. There were **23 concurrent tasks**, three
sequential tasks per process, not 69 tasks simultaneously or synchronized
batches. BLAS/Strided nested threading was disabled. The GS used eight threads
in a separate one-process CalcJob.

The 30-minute spectral allocation stopped at its 26-minute internal limit:
65/69 tasks were complete, task 34 was saved at 306/326, task 35 at 322/326,
and tasks 57/58 had not started. The full workflow ended with controlled exit
503 after its spectral child exhausted `max_segments=1`; it did not
automatically resume or finish successfully in one workflow execution.
Standard spectral continuation `aca6cff5-57c3-427a-81d2-77ebc15d6ee6`
reused the same GS/Code and immutable parent RemoteData. Its resource
calcfunction chose one node x four processes x two threads, one task each.
Logs confirmed resumption at 307 and 323, not iteration 1. It finished with
exit 0 and all 69/69 tasks (22494/22494 recurrence units). No stored inputs
were patched. Both deployments enforced the September 17 14:00 CEST deadline.

| Measured item | Result |
| --- | --- |
| GS / first spectral / continuation Slurm elapsed | 2m08s / 26m21s / 4m49s |
| Sum of allocation elapsed times | 33m18s |
| First GS allocation to final allocation end, including gaps | 37m45s; final job ended 13:40:33 CEST |
| Successful continuation recorded by AiiDA | 13:41:49 CEST |
| Gonçalo's supplied scientific-pipeline timer | 44m43.812s; begins after imports |
| Relative spectral L2 difference | 0.001003628122765067, or 0.1004% |
| Maximum absolute spectral difference | 0.0005961260218316777 |
| Maximum per-site relative integrated-weight difference | 0.0075282% |
| Per-site global peak positions on the sampled grid | Match at all 23 sites |
| GS energy difference | 4.3072532207588665e-9 meV |

These are **close-agreement results, not exact reproduction**. Our GS used seed
20260724; Gonçalo's supplied script did not set a seed, and his seed, saved GS
and environment were not provided. There was no shared controlled seed or GS.
The residual discrepancy has not been demonstrated to arise solely from the
seed. A 1e-6 truncation cutoff is not a 1e-6 error bound on the final spectrum.
Julia's comparison was independently reproduced locally from the reference
JLD2 and retrieved TSV with h5py/NumPy; all 7659 spectral values were finite.

The user explicitly authorized publishing these caveats and the **planned
same-Mac-architecture comparison**. The controlled next test will run both
implementations on the same Mac, share a saved GS, record a seed when creating
it, and match numerical settings/software while recording the thread budget.
Record the exact CPU model; a common architecture alone does not establish
identical CPUs or benchmark conditions. This test has **not been run**.

The private publication includes the exact engine, reference, historical AiiDA
submission/continuation scripts, compact outputs, comparison plot, and timings:
[L23 report at the published commit](https://github.com/nanotech-empa/aiida-itensor-spin/blob/a950312bdfe80b454815e73d7a2f97ea808ad97c/results/L23/README.md).
Historical launchers contain dated deadlines and site-specific paths: they are
not portable launch commands. General physics-input exposure remains separate.

### L101 preservation and Ritom continuation (September 15–17)

The last verified finalized backup is
`/ritom/scratch/cscs/cpi/goncalo/l101_maintenance_20260915/final_backup`;
the matching executable/environment snapshot is the sibling `runtime/`.
The preserved inventory has 899/909 final spectral tasks and ten recurrence
checkpoints, with 1094 target vectors per task. Its 922-file, approximately
17.24-GB manifest was checked before the September 17 continuation. This is a
dated verified input inventory, not a claim about current remote progress.

The ten saved task IDs and completed vector counts were:
454:1020, 455:869, 463:1049, 757:786, 766:755, 769:1044, 775:720,
778:1053, 781:906, 784:1072 (each target 1094). Preserve these files and
all completed tasks; never transfer the new L23 physics into this calculation.

New standard continuation `c54d4682-07df-4198-b368-e12ae33ca720` uses the
verified Ritom snapshot, with CalcJob `1fdd2f7d-0368-4d94-923b-e3f5d2e9c7f3`.
Its report selected two nodes, capacity eight processes/node, ten active workers
in total, two threads each, and one remaining task per worker. The requested
walltime was 24 hours. During this memory update local AiiDA still reports
Waiting; Daint/Slurm was not freshly queried during the maintenance window.
Recheck after the service returns before making progress or completion claims.

**Corrected current status:** former parent
`b52bb12e-bff1-4533-9ca8-3052ff94ec81` is now Killed (local DB verification
September 17), not merely paused. The new continuation's original description
still says paused and is historical text, not current process state. Existing
provenance was not rewritten. Ritom Computer/workdir and CP2K registration
details are in the [platform topic](aiida-aiidalab-platform.md#ritom-scratch-migration-and-isolated-codes-september-17).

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
- **Superseded performance expectation:** estimating a 23/6 speedup from
  worker counts alone ignored heterogeneous task costs. Gonçalo's impurity
  chi_zz vector construction alone took approximately 24m53s before its moment
  calculation. Most Daint workers finished early while three impurity channels
  dominated the tail. His vector-only iteration timer and our recurrence-plus-
  moments timer are not equivalent. Checkpoint writing was not the dominant
  cost in the inspected sample; no general checkpoint-overhead bound was measured.
- The L23 30-minute request had insufficient numerical time after reserving
  collection margin. Its safe continuation worked, but the first request was
  too optimistic and the two-workflow result must not be reported as automatic
  end-to-end success of the original full WorkChain.

## Physics Inputs and Scope

The WorkChain currently exposes chain length, impurity_site, and random seed;
threading and resource values are numerical controls. The working-case
couplings, temperature, frequency range, smearing, and DMRG/Chebyshev controls
remain fixed until Gonçalo reviews which are physically sound user inputs and
which should remain expert numerical settings.

CPU execution is the validated baseline for this publication; GPU acceleration
remains experimental, without a validated performance claim in the present
reference comparison. Earlier postponement discussions are not a standing ban
on later user-authorized GPU experiments. The implementation must remain valid
for general odd lengths such as L=11, 17, 23, 51, and 101 rather than
special-casing one benchmark.

## Open Follow-Ups

- Ask Gonçalo to review the published L23 residual differences and the proposed
  separation between physics and expert numerical inputs; L11 remains the
  same-GS corrected-moment reference.
- Carry out the planned controlled same-Mac/shared-GS comparison. Do not claim
  matching seeds alone will guarantee identical spectra.
- Resume monitoring the existing L101 Ritom continuation after maintenance;
  verify per-task recurrence advancement and final retrieval, preserving all
  existing results. The old plan to wait for L51 before any L101 submission has
  been superseded by the already existing L101 continuation.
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
- Recovery engine: `dd21c40`, `71e09f2`, `5ea2fb7`, `210f083` on
  `fix/scalable-segment-recovery`
- L23 review publication: `a950312bdfe80b454815e73d7a2f97ea808ad97c`
- L23 GS CalcJob: `2de433a2-4bf1-47d5-bff2-51344401a84d`
- L23 first/final spectral CalcJobs: `7b8e354b-f9b6-4ea7-b0bb-8d512a5ebb01`
  and `70b6d6cb-ad7f-4a86-a964-d017ce79eff2`
- L23 GS SHA-256: `c543cc77c399ad84b340e626bfdf2a1a9480ed04d9948be138672dfa7504eafd`
- Successful automatic-continuation WorkChain UUID:
  52da05d2-7c91-4332-a40d-e1ade9787b98

## Update History

- **2026-09-17:** Added v5/v6 recovery and latest L11 acceptance; recorded the
  completed L23 comparison, seed/GS caveats, verified private publication and
  planned Mac test; corrected overoptimistic concurrency/timing assumptions;
  preserved the L101 Ritom handoff and reverified the old parent's killed state.
- **2026-09-02:** Created the dedicated spin-chain topic; recorded the corrected
  Chebyshev convention, private repository, adaptive AiiDA design, successful
  two-segment L=11 validation, resource semantics, failed short-segment and
  legacy large-run lessons, and open physics/performance work.
