# ITensor Spin Chains, Model Hamiltonians and Adaptive Spectra

- **Status:** Complete general-spin/Hubbard Model app/backend integrated; tiny ED/DMRG/M06/M07 actualGUI/native cases closed with limits. Old paused research remains protected.
- **Last updated:** 2026-12-02
- **Native preparation verification:** 2026-11-16 for the unchanged frozen Model environment prepared/imported on x86_64 Tigu and native Block2 module checks; no new ED/DMRG/spectral calculation or research continuation.
- **Campaign verification:** 2026-11-14 for the current source/PR/release inventory and recorded November11–14 acceptance. Historical native/GUI evidence keeps its own source fingerprint; this memory update runs no scientific acceptance.
- **Handoff verification:** 2026-11-04 for published branch heads, November 2 squash merges and migration boundaries; no scientific calculation was rerun.
- **Last verified:** 2026-10-30 for L50 completion, retrieved files, Recovered history state, intentionally paused predecessors, installed runtime versions and exact GitHub branch heads; October 23 for independent Hubbard ED/DMRG and browser validation; October 26 for selective parent recovery and history regression tests. Earlier benchmarks retain their dated scope.
- **Related topics:** [platform and repositories](aiida-aiidalab-platform.md), [spin-polarized systems](spin-polarized-systems.md)

This topic covers Julia/ITensor spin and Hubbard model Hamiltonians, graph input,
DMRG/ED validation, Daint CPU optimization, and AiiDA orchestration. It is distinct
from the electronic-structure spin-channel behavior indexed in
[spin-polarized systems](spin-polarized-systems.md).

## December 2: Model app release and scope of the solver lock

In [Model app 0.3.1](https://github.com/nanotech-empa/aiidalab-itensor-spectra/releases/tag/v0.3.1),
Spin and Hubbard preview kernels share a local Julia solver lock. The two-kernel
browser case observed one Julia process at peak, two competing requests rejected,
and Stop terminating the corresponding owner. These were local previews. The
AiiDA form separately remembers the last accepted inputs and UUID, returns that
UUID on a queued duplicate, and allows an intentional identical submission
after re-arming. That guarantee is per form and does not extend across kernel
restarts. The [submission regression](https://github.com/nanotech-empa/aiidalab-itensor-spectra/pull/16)
used isolated submission boundaries and the real builder. The native Spin and
Hubbard reference cases are separate evidence. The saved-spectrum round trip
produced twelve downloads; the unrecovered-partial subcase had no selectable
fixture in that run.

## November 17–18: source capsules and fresh installation boundary

The paired schema 5 setup/catalog continuation and exact draft heads are in the
[platform handoff](aiida-aiidalab-platform.md#november-1718-complete-setup-candidate-and-deployment-boundaries).
Fresh GitHub readback confirms `nanotech-empa/aiida-itensor-spin` is public;
the November16 private-source restriction below is historical. No new visibility
change is authorized here. Source-capsule preparation now handles non-editable
pip installations by obtaining/verifying the exact source independently of
`find_spec()`, retaining the committed Project/Manifest rather than resolving
another Julia environment.

On the fresh ARM64 instance, localhost/Tigu registrations and the initial Daint
installation submission were observed. Existing Daint Slurm task 5374810 must be
checked/reused, not duplicated; its submission alone establishes no completion
or native solver qualification. The complete fresh-instance acceptance remains
pending. Preserve the accepted modern Model/Hubbard/DMRG feature and earlier
numerical evidence, while keeping older intentionally paused research protected.
Neither installing the backend nor this memory update resumes those processes.

## November 16: reuse the frozen Model and Block2 installation procedures

The maintained setup/catalog continuation is recorded in the
[platform handoff](aiida-aiidalab-platform.md#november-16-maintained-installers-and-tigu-module-preparation).
Carlo explicitly requires reusing installation knowledge instead of rebuilding
the procedure from memory fragments. Backend
`4f7f2f963bacb5e870fc118842004e31609c7c55` and official Julia 1.12.6 were retained
for the Tigu x86_64 preparation. The committed environment exactly matches the
November 11 qualified preparation:

| File | SHA-256 |
| --- | --- |
| `Project.toml` | `d57ca8566d07e89f7a9270de236d16f922da3277ef2c1cc3a71de26a52daa148` |
| `Manifest.toml` | `82e919f11c298f6bb9882cd4a3772c47cfd93aaffea3018d3f7b30662e9be28a` |

The existing `prepare-itensor-runtime.py` instantiated/precompiled that frozen
environment and imported its libraries successfully, then published a completed
module receipt. Compute-only preparation does not bind or replace a GUI home
depot. A clean exact source capsule supplied the private backend without copying
credentials or a research environment to the compute node. At that date the
source was private; its later public status is recorded above. No new solver implementation, package
re-resolution, numerical qualification or ED/DMRG/spectrum was claimed.

Block2 remains official 0.5.4 with owned launcher/standard-prefix checks.
Its x86_64 wheel declares MKL dependencies absent from the ARM64 wheel; the
complete architecture-specific dependency closure was used and native imports/
module checks passed. Do not copy ARM64 wheels or unrelated old research
prefixes. Installation/module evidence does not transfer the earlier GUI/native
DMRG results onto a new runtime or resume any older paused worker.

The setup/catalog pair stays draft/unmerged pending independent supported
fresh-instance acceptance. Modern DMRG/Hubbard/editor capabilities and all
earlier scientific evidence/limitations are retained.

## November 13–14: complete Model app integrated and tiny GUI suite closed

**Supersedes the old chain-only/held-feature integration queue for this
campaign.** Carlo explicitly required the latest complete app, including the
Hamiltonian editor and Hubbard solvers; the September fixed-input/Gonçalo TODO
was not a new prohibition on exposing already-implemented parameters.
Current main commits are app
`b80d059fca3e7fe121a031484079850d5295faf1` and backend
`4f7f2f963bacb5e870fc118842004e31609c7c55`. The current-base paired integration
preserved 27 editor/general-spin/Hubbard/runtime/static implementation blobs from
the selected `d4f189f4ad9f9496758bfda8a4806716441e48c2` branch exactly, then
added focused current-base recovery/export fixes. Both supported-core CI jobs
passed on the reviewed integration heads.

The actual browser suite exercised editor/model compilation, general mixed-spin
and Hubbard ED/DMRG, supported localhost paths, views, exports and durable
reopening. It did not qualify an unfinished physics path by inventing a tiny
chain-only substitute. New native stages were serial and small, with exact
budgets recorded per GUI review. Existing numerical checks remained active.

The official Julia 1.12.6 Linux aarch 64 binary was checksum-verified. The frozen
committed Project/Manifest and private depot were prepared separately; fresh GUI
kernels and Code wrappers use the supported `ITENSOR_SPIN_JULIA_DEPOT` binding or
guarded documented fallback. Do not point a new GUI at an unrelated old depot.
Official Block2 0.5.4 cp312 Linux aarch 64 used a **standard pip --prefix layout** with
`lib/python3.12/site-packages` in its scoped launcher environment. A trial
`--target` layout broke launcher RECORD ownership and was rejected rather than
weakening the checker. This is a native-runtime prefix, not the abandoned pyBIS
dependency-prefix workaround. Existing runtime hashes/recipes are retained for
future maintained setup #14/catalog #13 installers.

M06 initially failed before spectral tasks because the recorded native launch
path was wrong; no ground state rerun was justified. After focused backend/app
corrections and explicit user recovery authorization, only the owned paused
child was stopped. Recovery root `e4960c15-345e-4c4b-8348-348d8cccc4b0` reused
ground state `7daffadf-6ede-463c-8c4f-173bbc59f7ad` and completed 9/9 spectral
tasks; an18-state same-kernel reference audit passed. Original failed root
`41247945-20b1-4152-a2de-e348dcba0227` remains distinct preserved provenance.
Actual browser downloads/reopen and stale-link invalidation passed after
[app 7](https://github.com/nanotech-empa/aiidalab-itensor-spectra/pull/7) /
[8](https://github.com/nanotech-empa/aiidalab-itensor-spectra/pull/8).

M07 root `56d73fdd-361d-42d9-bc74-e041bffcc0a7` tested the reviewed sector
selection at−1/+0.5 meV and ground-sector-only 9tasks, with 81 checks against an
eight-state dense reference. Corrected selected sectors/exports/reopen passed;
optional manifold/race/scale/convergence limits remain explicit. Current app/
backend commits are in the private release handoff; metadata 0.4.3.dev 0 does not
constitute a published official release.

This modern Model/ORCA DMRG inclusion does **not** revive old paused L50/L101/
QPU/research experiments. Their dated checkpoints and validated results below
stay protected, and no historical production record was relabelled or restarted.
Fresh full-environment and setup/install acceptance remain later phases.


## Verified Current State

- The October 8 deployment and publication audit is recorded below. The
  September 17 L101 checkpoint inventory refers to a different ground state
  from the current production run; its 1094-vector target must not be mixed
  with the current 1474-vector target.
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

## L50 completion and BLAS continuation (October 16–30, 2026)

**Supersedes the active-run status and block-2 production baseline in the dated
October 11 entries below.** WorkChain
`b6e8d8c5-d409-423e-a88a-dc625214e15d` completed on **October 30 at
07:17:41 UTC / 08:17:41 Europe/Zurich**, exit 0. All **300/300 spectral tasks**
(two ground states × 50 sites × three channels) and **216000/216000 recurrence
units** are complete. Each task stores 720 vectors under the corrected
`chebyshev-2n-minus-1-v2` convention. Spectrum, collection report and 300-row
task-timing table were verified as nonempty retrieved SinglefileData; final
failure diagnostics report no worker-step failure or OOM. This establishes
successful execution/collection, not convergence of the final spectrum against
an independent reference. Some tasks reached the 8000 bond cap and exceeded the
requested compression cutoff; scientific review remains necessary.

| Retrieved result | AiiDA UUID | SHA-256 |
| --- | --- | --- |
| `spectrum.tsv` | `c049b0ea-61ef-4bb5-9a09-c2409cb44eec` | `a9472aaae3c001239f2f458b717e2545d24b2152959198de973d624dbab3d4c2` |
| `collection_report.txt` | `3349d33f-9778-43b4-8649-55719d254c75` | `1fe6fc722a94c595deeed185b9b567da0e3c0a544d54d66643c6d8c74cbc246a` |
| `task_timings.tsv` | `a241f4b2-259c-4bbf-a93c-e7fd6c34aeea` | `069257014408ab72296a2e80af6bbc3a35e62cf3cddc212401bab6abd9d31545` |

The supported continuation was submitted October 16 from segment
`6f03d490-427f-497a-8428-9bd861dd2631`, reusing **288 completed tasks** and
**212239/216000** saved units. A separately registered Code
`cfc0094b-eeef-4766-9fe8-5c8e67ec1336`
(`itensor-spin-segment-0.4.3-bondcap-blas8-20261016`) uses source
[c269a15](https://github.com/nanotech-empa/aiida-itensor-spin/commit/c269a154165b674160e99fdb0f3677ec2b8a160b)
and runtime-manifest SHA-256
`12307e521d8e412c07cacc09ddeb93fcedd32842062d7ab87e34a3f1478bed02`.
The advancing-checkpoint physical preflight passed **24/24** checks, including
dense and QN-conserving MPS, before production submission.

The execution policy is **one Julia thread, eight BLAS threads, one Strided
thread, unthreaded BlockSparse contraction kernels**. The historical
`threading_mode=blocksparse` remains part of the checkpoint identity;
`kernel_threading_mode=blas` and recorded actual thread counts describe the
new execution. Existing completed files retain their original metadata.
Scientific inputs, recurrence identity, moments, cutoff `1e-8`, cap 8000 and
parent checkpoint files were preserved; thread-policy roundoff can differ.

The 12 expensive remaining tasks initially used **four nodes × three workers
per node × eight cores/worker, 256 GiB/node**. This reduced actual worker
density compared with the earlier six-worker/node OOM layout. It is a
validated continuation configuration, not a claim that the generic OOM-backoff
defect below was fixed. The workflow automatically repacked its tail from four
nodes to three, two, then one node. The final spectral CalcJob UUID is
`6fa9d8d9-590c-4092-8fd8-96ed67be4874`; the continuation completed in 15 segments.
Completed task counts alone remained at 288 for many batches while the central
recurrences advanced. Status estimates must use per-task remaining steps and
the slowest recent rate, with queue/startup/collection delays reported separately.

### Missing parent task and successful targeted recovery (October 26)

After a container/daemon restart at 07:39 UTC, the completed ninth batch was
retrieved at 07:43 UTC, following transient CSCS authentication/banner errors.
The parent still showed Waiting for that already finished child, but a read-only
status RPC returned `NO_ROUTE`; the broker had no ready process tasks. The
parent checkpoint and inputs were present, all its previous children had finished
successfully, and no new allocation had been submitted. **Observed failure:**
the parent was not loaded by the daemon. **Unproven cause:** a RabbitMQ
consumer/acknowledgment timeout; no such evidence was found in the available
AiiDA logs, and broker-side logs were unavailable.

Under explicit user authorization, only the existing continuation parent was
reloaded through the installed process-controller API:
`continue_process(parent_pk, nowait=False, no_reply=True)`. The durable parent
UUID stayed `b6e8d8c5-d409-423e-a88a-dc625214e15d`; this was not a new scientific
parent. It consumed batch 9 once, created batch 10, and resumed automatic
continuation through successful completion. Parent input UUIDs and all 206
protected backend source files were verified unchanged. No daemon restart,
whole-profile repair, stored-input modification or package upgrade was used.
The version-specific procedure and its stopping conditions are in
[the selective-recovery guide](../../references/aiida-aiidalab-workflow.md#selective-recovery-of-a-missing-parent-task).

The only unfinished processes verified on October 30 were the intentionally
paused superseded chain:

- Original full parent `5137eda4-09ef-4c0c-a1e6-b3a92f01f4a3`.
- Its adaptive child `db9ae06e-6246-4b65-a611-d58d7a42e264`.
- Its superseded queued CalcJob `04f16b15-95c7-4b95-8beb-44c6185cb8cf`.

They were left untouched; **no repair target remained**. Do not revive them
because `verdi process list` displays them as unfinished. A direct scheduler
check on October 30 was blocked by renewed CSCS public-key authentication
failure. The user was asked to renew CSCS authentication; no SSH-agent/key/config
workaround was attempted. Completion and retrieved results were verified locally.

### History now follows the existing continuation

App commit
[37de279](https://github.com/nanotech-empa/aiidalab-itensor-spectra/commit/37de27986db5b59340cb2ce27b0d864d7344a3d0)
adds `AdaptiveSpinSpectraWorkChain` to active/completed recovery lookup. A single
mutable `restart_source_uuid` extra links the existing BLAS continuation to the
original full parent. Matching requires the same ground-state UUID and spectral
settings, excluding only execution keys `kernel_threading_mode` and `blas_threads`;
cutoff, cap and frequency-grid differences still reject a match.

The original history row showed **Continuing** during execution, suppressing
an extra Continue action. On October 30 it was verified as **Recovered,
300/300 tasks, Open results**. The viewer resolves the continuation spectrum and
the original ground-state data without rewriting provenance or falsely marking
the old paused process finished. A fresh Search page/kernel is needed to load
updated Python code in an already-open notebook. The focused suite passed
**12 tests** with app-discovery audits before/after, including the transition
from active adaptive continuation to completed recovered results, missing
spectra and mismatched numerical settings. Existing L24 recovered display was
also verified unchanged.

## Integrated spin graphs and Hubbard models (October 21–23)

**Decision:** one model-Hamiltonian app with a Model selector, shared drawing,
import/export, text and solver concepts, and separate spin/fermion compilers.
The original chain GUI remains available. General graph and Hubbard work now
lives in the original app; the separate graph notebook is a retained development
entry, not the sole interface. The user required protection of the weeks-long
L50 calculation and deferred merge/integration decisions until its completion.
Completion is not itself authorization to merge or upgrade the platform.

### Spin graph input, operator language and solvers

The graph editor supports arbitrary connections, mixed site spins, editable
couplings, Undo, CDXML import with explicit review, graph text, and complete-model
JSON. A single initial `chain`/`sites` declaration defines topology; individual
`site N S=...` changes set mixed spins rather than appending another declaration.
The chain-plus-defect example and `graph_cli` validate/export a complete model
without starting calculations. Text and sketch use the same model; complete
exports retain H, named coefficients, solver, order and convergence controls.
Chemical bond orders/distances do not infer J. Arrange/automatic layout after a
new bond changes coordinates only, with coupling-label collision handling.

A restricted AST operator language with a built-in guide compiles expressions
such as `sum_edges(J*dot(i,j) + K*dot(i,j)**2)`, XXZ and anisotropy/field terms.
It preserves same-site operator order and checks Hermiticity without assuming
Sz conservation. Biquadratic coupling is independent for spin 1 or higher.
No arbitrary Python/Julia evaluation is used.

Spin ED includes the full Hilbert space, zero-temperature equal weighting of
degenerate ground states, energy levels, pair correlations and local isotropic
transition weights, including elastic weight. Selecting a site changes its local
spectrum. Its **256 basis-state** limit produces an explicit size message and
DMRG suggestion; it does not silently change solvers.

General spin DMRG compiles the same AST to single-site products and an MPO,
without constructing the full matrix. Expansion is bounded at 20000 terms and
local dimension 33. The first scope is one ground-state candidate, magnetization,
correlations, entanglement and convergence diagnostics; local excitation spectra
and degenerate-manifold averaging remain deferred. Starting controls include
maximum sweeps, staged bond caps/noise, truncation cutoff, energy-change and
residual tolerances, initial bond, Krylov size, seed and time budget. A residual
checks an eigenstate, not necessarily the ground state. Real-Julia validation
includes small ED comparisons, site-label permutation checks, a 12-site spin-1
AKLT case and a 40-site transverse-field model beyond the ED preview limit.

The ordering button uses compiled interaction supports, including interactions
not represented by drawn edges. Normalized local Frobenius norms weight the spin
terms; multi-start BFS/DFS and bounded local swaps minimize weighted interaction
span and report cut scores. Applying a proposal preserves original physical site
labels and maps observables back. Drawing layout and MPS order are independent.
The absolute possible bond ceiling at a cut is the smaller left/right Hilbert
dimension; actual rank depends on the state and order. A four-spin-1/2 model has
absolute maximum 4 for every ordering. Crossing counts/ordering scores are
heuristics, not a formula for its actual rank or a guarantee of DMRG speed.

### Isolated local runtime and UI safeguards

The app exports four exact committed Julia source/environment files from backend
`f937824292a918867ed653aebc9ba900d458c765` into a checksummed
`itensor-model-runtime-v1` snapshot; `model_runtime` resolves explicit config or
`ITENSOR_MODEL_RUNTIME` without replacing the installed L50 backend. The configured
runtime was `f937824-general-spin-v1`, using Julia 1.12.6, ITensors 0.9.30 and
ITensorMPS 0.4.1. A private depot/cache precedes the existing depot as read fallback;
no package installation was used to enable the preview.

The local preview permits one owned DMRG process at a time across spin/Hubbard,
one Julia/BLAS thread, at most 128 sites, bond cap 512, 40 sweeps and 30 minutes,
with a conservative 1024 MiB tensor-storage guard. That guard excludes Julia/runtime
overhead and is not a measured RSS guarantee. Stop terminates only the owned
preview subprocess. Per-run model, order, settings, logs and source checksums are
saved outside repositories. First-run Julia compilation is warmup, not Julia
installation. Hubbard additionally copies its Julia driver into the run directory
and checkpoints after each complete sweep; a GUI resume action is not implemented.

Integrated frontend changes preserve the existing chain submission path and
hide chain-transfer actions for Hubbard. Frontend guards keep unsupported model
Codes blocked. No general-Hamiltonian production Code was registered. Expanded
notebook output hooks cover classic/Lab, and ED plots render explicitly as PNGs;
no nested result-output scroll is intended. Production backend/runtime files,
Codes, scientific inputs and daemon were unchanged during model development.

### Fermionic Hubbard / extended Hubbard implementation

The integrated Model selector offers **Hubbard / extended Hubbard** with drawing,
its own text/CLI grammar, complete-model JSON and constrained carbon-only CDXML
import. Imported chemical bond orders do not define t; U/t/V defaults are explicit,
and ambiguous/unsupported fragments require review. Real, spin-independent
hopping and arbitrary undirected density-interaction pairs are supported.
The convention is **eV**:

```text
H = -sum_(i<j,sigma) t_ij (c†_i,sigma c_j,sigma + c†_j,sigma c_i,sigma)
    +sum_i [U_i n_i,up n_i,down + epsilon_i n_i]
    +sum_(i<j) V_ij n_i n_j
```

Densities are unshifted; every undirected V pair occurs once. Electron sites have
four local states. Fixed particle number and Sz are explicit. Spin-graph matrices
are not reused as fermionic operators. Independent occupation-bit ED, including
Jordan-Wigner signs, has a **1024 sector-basis-state** guard. DMRG uses native
ITensor `Electron` operators with conserved particle number and Sz. Outputs include
energy, S², densities, double occupancy, spin/charge correlations, one-particle
density matrix and natural occupations. The CLI validates/exports only.

Hubbard starting controls are 16 maximum sweeps, bond cap 128, cutoff `1e-8`,
energy-change tolerance `1e-6` eV, S²-change tolerance `1e-3`, residual tolerance
`1e-4` eV and 600 s budget. Staged growth/noise and two consecutive stability
checks are starting settings, not convergence guarantees. The optional Sz=0/Sz=1
comparison is identified as a singlet-triplet gap only when both convergence and
S² assignment checks pass. No broken-symmetry mean-field factor of two is applied.

**Independent validation at app commit `9de64de`:** 146 full app tests passed;
13 Hubbard tests also passed after final fixture adjustments (not an additive
suite total). Real Julia/ED checks on a four-orbital model with non-neighbor
hopping and V passed for natural, crossed and proposed orders; natural order also
checked Sz=1. Maximum energy error was `3.44e-15` eV, spin-correlation error
`3.14e-9`, charge-correlation error `7.57e-9`, and one-particle-density error
`1.09e-8`. Analytic dimers, independent full Jordan-Wigner matrices and
noninteracting-chain filling were checked separately. Live browser tests covered
ED/DMRG, text/drawing/Undo, ED size guard, ordering, complete export, owned-process
stop/restart, two-sector results and expanded output. These tests validate the
bounded implementation, not arbitrary large-system ground-state convergence.

### Phenalenyl paper reference: implemented fixture, uncompleted benchmark

Reference: Catarina et al.,
[Conformational Tuning of Magnetic Interactions in Coupled Nanographenes](https://doi.org/10.1021/acs.nanolett.4c03518),
[SI](https://doi.org/10.1021/acs.nanolett.4c03518.s001),
[Materials Cloud dataset](https://archive.materialscloud.org/record/2024.187)
(DOI `10.24435/materialscloud:ze-41`). The user supplied `phena.pdf`; paper, SI and
relevant public author Julia helpers were examined before defining the fixture.
The author source confirms V once per undirected pair: its `0.5*V` sums both
neighbor directions. Avoid applying another factor of two.

The planar 26-carbon/26-electron preset follows the SI graph and ordering:
`t1=2.7 eV`, `U=2.7*t1=7.29 eV`, `V1=0.4*U=2.916 eV`, with angle-dependent
central hoppings from SI S10–S18 (`q=1.646`, `t_sigma0≈7.28 eV`). Author code
rounds the latter to 7.276 eV; this does not change the planar first target.
Approximate paper gaps are 47, 33 and 17 meV at 0°, 19° and 32°. The reference
uses energy/S² stability criteria and bond dimensions up to about 5000. Its
optional total-spin penalty was not silently added to our Hamiltonian.

**Failed bounded pilot, not a reproduction:** cap 64, eight sweeps at 0° gave
Sz=0/Sz=1 energies 17.76925717692989 / 17.790009901628828 eV, S² about 1.056 /
2.057 and residuals about 4.06 eV. The raw **20.7527 meV sector difference is
not a converged singlet-triplet gap**; spin assignment, residual and truncation
checks failed. The published 47 meV result has not been reproduced. The local
512 cap/storage guard cannot simply be presented as supporting the paper's
roughly-5000-dimensional protocol.

Static ordering metrics improved weighted span from 854.249 (drawing-row order)
to 536.472 (paper order) and 456.977 (heuristic proposal); conservative tensor
estimates at default cap 128 were about 867/545/525 MiB. These are heuristic/
storage estimates, not measured speedups or converged entanglement comparisons.
A matched, converged 26-site comparison remains open.

## Canonical notebook fix and consolidation handoff (November 1–4, 2026)

The completed L50 viewer exposed the same nested-output scrollbar previously
fixed only in the simulation editor. The fix now applies the shared front-end
full-page style to submission, search, restart and results widgets, removes
result-table/JSON height limits, and sets consistent no-scroll metadata in the
canonical tracked entry notebooks. Generated numbered notebooks were left
outside source changes. Thirty-one affected tests, changed-file Ruff and
app-discovery checks passed. Browser validation loaded the recovered L50 from
the tracked results entry point in Classic Notebook and JupyterLab, including
selected-site plots, diagnostics, expanded inputs and heatmap transitions;
submission, history and restart entry points also expanded without submission.

[App PR 2](https://github.com/nanotech-empa/aiidalab-itensor-spectra/pull/2)
was explicitly **squash-merged on November 2** into
`feature/general-spin-graph-ui` as
`d4f189f4ad9f9496758bfda8a4806716441e48c2`. Its tree exactly matches the tested
head `c10fae875918614259b00ab92e5da87d4b1c1e77`; the canonical checkout is
synchronized and the merged task branch was deleted locally and remotely.
This supersedes the October 30 frontend head below. It does **not** merge the
model-Hamiltonian feature branch into main or combine the parallel graph and
BLAS backend branches.

[Skill PR 61](https://github.com/nanotech-empa/aiida-aiidalab-dev/pull/61)
was squash-merged into main as
`bca10993e77fac7847ac3a88a6ac27533ce163cf`. The rule explicitly makes canonical
Git-tracked notebooks/imported modules the development targets and requires
page-flow layouts across app entry points, while allowing scrolling inside
actual input controls. All 25 packaged development-skill files matched the
merged source. The remaining local task branch was removed after the user
explicitly confirmed that old merged branches should be deleted.

On November 4, fresh remote inspection reconfirmed the frontend feature head
above and backend heads `f937824` (general spin graph), `c269a15` (BLAS L50),
`6d9867d` (kernel benchmark) and `8642051` (segment recovery). These sources
are preserved on GitHub; production model adapters, modern-runtime
qualification, backend integration, DMRG spectra and convergence of the
26-orbital Hubbard paper benchmark remain open. The 47 meV paper gap is still
not reproduced by the unconverged bounded pilot. The local Julia model runtime
is rebuilt from `f937824` using the app's committed runtime exporter and the
checksum manifest, independently of the AiiDA BLAS backend.

The user intends to consolidate two Docker development instances into one
finalization workspace. The source-instance handoff includes hash-verified
L50 spectrum/report/timing text files and small validation/runtime manifests.
It is not an AiiDA provenance/database backup. Preserve the profile database
and repository separately before deleting data volumes, and never revive the
superseded paused L50 chain or terminated L101 merely to reconstruct an app.
The broader repository audit is recorded in
[the platform consolidation record](aiida-aiidalab-platform.md#two-instance-consolidation-audit-november-4-2026).

## Publication audit and merge boundaries (October 30)

Exact branch heads were compared against GitHub; no relevant open PR existed
for these new branches at this audit. Source is pushed, **not merged**:

| Repository | Branch | Exact head / ownership |
| --- | --- | --- |
| [aiidalab-itensor-spectra](https://github.com/nanotech-empa/aiidalab-itensor-spectra/tree/feature/general-spin-graph-ui) | `feature/general-spin-graph-ui` | `37de27986db5b59340cb2ce27b0d864d7344a3d0`; integrated spin/Hubbard frontend and recovery history |
| [aiida-itensor-spin](https://github.com/nanotech-empa/aiida-itensor-spin/tree/feature/general-spin-graph) | `feature/general-spin-graph` | `f937824292a918867ed653aebc9ba900d458c765`; graph schema and general spin MPO/DMRG engine |
| [aiida-itensor-spin](https://github.com/nanotech-empa/aiida-itensor-spin/tree/perf/l50-blas-continuation) | `perf/l50-blas-continuation` | `c269a154165b674160e99fdb0f3677ec2b8a160b`; completed L50 execution policy; missing remote branch published during this audit |
| [aiida-itensor-spin](https://github.com/nanotech-empa/aiida-itensor-spin/tree/perf/single-task-kernels) | `perf/single-task-kernels` | `6d9867dec5f45b5d94cc66a4622117eaf71f32b6`; prior benchmark evidence, already synchronized |
| [aiida-itensor-spin](https://github.com/nanotech-empa/aiida-itensor-spin/tree/fix/scalable-segment-recovery) | `fix/scalable-segment-recovery` | `8642051a9bfa5d2352caed1c79a967e84cb17018`; earlier recovery implementation plus newly archived historical launchers |

Graph and BLAS backend branches are parallel descendants of the spectral-bond-cap
base `6ba7099`, not one already-integrated implementation. Do not replace the
installed BLAS backend with the graph branch or assume a feature push updated main.
The app includes legacy-backend compatibility guards; production graph/Hubbard
submission adapters and modern-platform qualification remain separate work.

Verified installed versions: Python 3.12.11, AiiDA 2.8.0, AiiDAlab 26.5.2,
ipywidgets 8.1.8, backend 0.4.3.dev0 and app 0.3.1. The named frontend branch
retained this old environment to protect L50; that does not lower the general
modern support floor. Decide qualification, runtime upgrade and merge order
explicitly now that L50 has finished. No package upgrade or app/backend merge
was performed in this chat.

The 11-worktree audit also found two untracked September L101 v5 launchers.
Byte-identical copies were committed as `.py.txt` in
[the historical archive](https://github.com/nanotech-empa/aiida-itensor-spin/tree/8642051a9bfa5d2352caed1c79a967e84cb17018/docs/historical-launchers),
with content hashes and a warning that they refer to the earlier v5 ground state.
Only AST syntax was checked; neither launcher was imported or executed. Original
working files remain local and untouched. This archive is not authorization to
resume the terminated L101 campaign.

Tracked app/backend working trees were clean after publication. Numbered user
notebooks/checkpoints and one executed prototype notebook differ through outputs,
execution metadata and an empty cell; they remain local and were not committed
as source. Raw articles, run caches and large calculation artifacts were not
published to Git. Reproduction scripts are in the feature branches' `validation/`
directories. Julia environments, Code registrations and checkpoint paths remain
instance/deployment state, not guaranteed by a source push.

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
- The legacy block-sparse CPU policy caps selection at two Julia threads per
  process. The separately registered October 16 BLAS policy above explicitly
  allocates eight CPU cores/worker with one Julia thread; it must not inherit
  the old cap or be confused with eight Julia threads.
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

### L101 pause, broader reconstruction and publication audit (October 8)

**Verified production identity:** restart WorkChain
`442684f2-65b4-486b-8fbd-f9fdd31669a0`, adaptive child
`bfa71143-b8c7-4638-8d50-35dded5d24de`, ground state
`9d941100-9de6-4492-8da5-5d6cd168359c` (SHA-256
`af0ca9dd645a1884c3eee6351f2f92c83f25aed098bf62b19fdd3f28cddbb16b`).
The ground state was created on September 20, so this is not simply the
September 15 backup inventory above. The case has a spin-half impurity at
site 51 in a 101-site spin-one chain, J=18.4, JL=16.7 and JR=51.1 meV,
seed 20260724 and three symmetrized initial states. All 909 saved recurrence
checkpoints were independently checked against this ground-state hash and
had spectral cutoff 1e-8. The saved temperature is 4 K; exported spectra
remain separate by initial state and are not a thermal average.

Last successful segment `4b4117de-7c29-4a5b-a1fe-78f438c854eb` and RemoteData
`9058e3b7-9381-4cb4-979d-1b9f6aefc819` preserve 891/909 completed tasks and
1322972/1339866 recurrence units. The 18 unfinished tasks are exactly the
three channels at sites 51 and 52 for all three initial states. Their saved
vector counts range from 459 to 639, each targeting 1474. Read-only remote
inspection verified 891 final task files and 909 recurrence checkpoint files;
the latter include checkpoints for completed tasks.

**Performance diagnosis:** the last segment added 84 iterations **in total
across those 18 tasks**, not 84 per task, in 35906 s of engine time. For task
454, the preceding segment ended at vector 456 with maximum bond dimension
9989 and an 8039.7-s iteration; the last segment ended at 459, dimension
10221 and an 8834.2-s iteration. The deployed engine has no explicit L101 bond
cap. The deadline forecast reserves at least 600 s or twice the preceding
iteration time before starting another iteration, which increasingly reduces
useful work per segment. Startup and final checkpoint handling in the sampled
worker logs were much smaller than the recurrence cost.

The remaining 16894 aggregate iterations divided by this measured throughput
gave roughly 80 additional days of segment execution. This is a conditional
rate extrapolation, not a scheduler request or reliable finish date: queue
gaps, further growth and budget limits are excluded. Existing controls were
24 segments per approval window and 10000 node-hours. The user approved
pausing this impractical run and preserving its state.

All three active L101 processes were paused through the supported AiiDA CLI.
The new segment `a3a4ab9e-2668-4349-bde9-ed2fef0a3916` was cancelled in Slurm
after about 20 minutes; all 18 logs still ended at their checkpoint-resume
message, with no newly completed iteration logged. Its allocation was verified
absent from the queue. Prior scientific files and AiiDA provenance were not
rewritten or deleted. **Do not blindly play the paused parent:** its current
CalcJob pointed to a cancelled allocation. The subsequent explicit user
decision superseded this temporary pause: both WorkChains and the CalcJob
were terminated through `verdi process kill` and verified **Killed** on
October 8. No current L101 process can continue. Any future continuation
requires a new explicit request and a new supported WorkChain from the
preserved immutable RemoteData. L50's parent and current CalcJob were
independently verified unpaused; Slurm still reported its job running.

**Why 1474 vectors:** saved GS energies are -2585.4354579379 and
1837.0980588818 meV, giving full bandwidth 4422.5335168197 meV. The original
smearing parameter is 1.5 meV. The deployed rule is
`round(ceil(bandwidth / smearing) / 2)` with Julia's ties-to-even rounding,
giving 1474 vectors and 2947 moments under the doubled-moment convention.
The requested 0–100 meV output grid does not restrict the Hamiltonian's
expansion bandwidth. Full-bandwidth mode avoids explicit energy filtering;
simply substituting 100 meV would let high-energy components fall outside the
stable rescaled Chebyshev interval.

**Reduced-bandwidth check:** the existing production library's energy-filter
mode was exercised on an isolated six-site spin-half Heisenberg chain,
J=100 meV, central zz task, identical exact GS in both modes, cutoff 1e-10,
output 0–100 meV and smearing parameter 5 meV. Full bandwidth 374.3577 meV
used 38 vectors; filtering at effective bandwidth 160 meV used 16 vectors,
Krylov dimension 12 and one sweep. Each reconstruction was compared with its
matching exact-diagonalization reference. Relative spectral L2 errors were
2.38e-14 for full bandwidth and 4.94e-9 for filtered bandwidth; the filtered
maximum absolute moment difference was 9.41e-9. Their broadened spectra
differed by 28.81% relative L2. Identical smearing parameters do not enforce
identical kernel widths across bandwidths, and filtering adds many Hamiltonian
applications. First-call timings include compilation and establish no
production speedup. This is not an L101 scientific acceptance test, and no
filtered production replacement was submitted.

**User-approved 3 meV provisional reconstruction:** scalar metadata and tiny
moment datasets were read with `jldopen` without deserializing the large MPS
vectors. Only the valid `2*completed_n-1` prefix was used for each task; the
uncomputed allocated tail was excluded. All 909 tasks were reconstructed with
the same fixed Gaussian damping in Chebyshev angle,
`exp(-0.5*(sigma_angle*n)^2)`. The approximate Gaussian **standard deviation**
is 3 meV at 100 meV and 1.419 meV at zero; this is neither uniform energy
broadening nor a new original-Jackson run with smearing parameter 3 meV.

The channel sum preserves `zz + 0.5*pm + 0.5*mp`, producing 101 site spectra
for each of the three separate initial states. All combined samples were
finite. Using 80% rather than all saved orders changed individual task spectra
by at most 0.1606% relative L2 and combined site spectra by at most 0.0984%.
This is an expansion-order sensitivity check, **not a final accuracy bound or
proof that the original calculation finished**. Independently reconstructing
six completed-task spectra with the original deployed Jackson indexing matched
their stored outputs to maximum absolute difference 5.13e-14.

The broader reconstruction has 2146 negative combined samples, all away from
the unfinished central sites, with minimum -4.04924e-4. Negative values remain
in the exported data; non-positive values are masked white only in the
logarithmic heatmap. These white patches are not missing tasks. The origin of
the negative intensities remains unresolved: do not attribute it solely to
truncation or reconstruction, claim physical convergence, clip it silently, or
mark the production WorkChain successful. Gonçalo discussion is the next
scientific step. Scripts, moment exports, TSV/NPZ data, plots and JSON audit
records exist locally, but have not yet been published in the scientific repo.

**L50:** standard WorkChain `5137eda4-09ef-4c0c-a1e6-b3a92f01f4a3` is a fresh
two-impurity run with cutoff 1e-8 and spectral bond cap 8000, using two initial
states and 300 tasks. Its last parsed segment completed 280/300 tasks and
210042/216000 units; segment 2 `276c68d7-197b-47ba-89c5-562e66e76c9d` continued
the remaining 20 tasks on two nodes, ten workers/node, two threads/worker.
It remained running during the October 8 audit and was not paused with L101.
One impurity-site task grew from around 1 s/iteration at dimension 130 to
14–15 min/iteration near dimension 5500. These are task-specific observations,
not a completion-time prediction.

**Initial Git and deployment audit, freshly fetched October 8; unpublished
findings below were subsequently resolved by the preservation publication:**

- The installed workflow is editable from branch `feature/spectral-bond-cap`,
  based on published commit `747afc90237986ed7dcec7098c4d1a4c3f4ca8ae` on
  `feature/spin-sector-ensemble`; installed version is 0.4.3.dev0. Every one
  of the 20 L101 deployed manifest files matches that committed base. L101
  Code is `itensor-spin-segment-0.4.3` on `daint.alps_lp83_ritom`.
- L50 uses the isolated `itensor-spin-segment-0.4.3-bondcap` deployment. All
  22 manifest files match the local working files, but seven differ from or
  are absent at the published HEAD. Bond-cap implementation, diagnostics,
  license, documentation and validation files are uncommitted and unpushed.
  Publishing must preserve the exact tested runtime rather than silently
  changing either active engine.
- The installed app is `nanotech-empa/aiidalab-itensor-spectra` 0.3.1, branch
  `feature/spectral-bond-cap-ui`, based on published
  `b7aec7b571a535e564beca0e0a97dd146c52d8d6` on
  `feature/spin-sector-ensemble-ui`. Uncommitted work includes bond-cap
  controls, per-state measured bond/timing details, input summaries and
  replacing retained ORM instances with UUIDs. Eleven numbered notebook
  copies have identical cell types/source to canonical notebooks and are
  generated artifacts; exclude them and notebook checkpoints from commits.
- Workflow
  [PR #2](https://github.com/nanotech-empa/aiida-itensor-spin/pull/2) and
  [stacked PR #3](https://github.com/nanotech-empa/aiida-itensor-spin/pull/3)
  remain open for localhost and mixed-spin support. The later published
  sector/restart branch has no PR; the app has no PR. Published branch heads
  are synchronized with the local base commits, but these features are not
  all on `main`. No GitHub Releases were listed for either repository.
- A separate workflow branch `fix/monotonic-spectral-segment-index` has
  uncommitted cumulative numbering changes and its regression test. AiiDA
  core branch `fix/restart-child-after-limit-reset` has an uncommitted restart
  fix and tests and is 281 commits behind freshly fetched upstream `main`.
  This core checkout is **not installed**: production imports AiiDA 2.8.0
  from site-packages. Existing September/October test records are historical
  evidence, not fresh validation on current upstream. Do not publish that
  stale core branch without rebasing/reproducing against current upstream.
- Recovery checkout has two untracked historical v5 continuation launchers.
  Review/archive these separately; do not treat them as current production
  launch commands. The initial Git inspection ran no repository-wide tests,
  package upgrades, deployment changes, commits or pushes.

**Publication authorized to protect against container loss:**

- The workflow/engine branch
  [`feature/spectral-bond-cap`](https://github.com/nanotech-empa/aiida-itensor-spin/tree/feature/spectral-bond-cap)
  was pushed through `6ba7099bc828e92a1baaa4f80c1a6ebc5f434caf`.
  Implementation commit `e42a421e2dd6669c8b5d8faec9a21ea5d8ba2397` preserves
  the exact bond-cap code used by L50. Subsequent commits preserve restart
  snapshots, historical L50/deployment launchers, reflection diagnostics and
  the October 8 L101 scientific diagnostics. No active executable, package
  installation or daemon was changed by this publication.
- The app branch
  [`feature/spectral-bond-cap-ui`](https://github.com/nanotech-empa/aiidalab-itensor-spectra/tree/feature/spectral-bond-cap-ui)
  was pushed at `a281a63a804ad17fe571a7fdf0e9cabe1dc53625`, including cap
  controls, measured per-state task diagnostics, input summaries and UUID
  lifetime fixes. Generated notebook copies/checkpoints were excluded.
- The isolated workflow numbering fix was committed and pushed at
  `2a9aa239bafd614e0b5b86fe813859f4a15032c8` on
  [`fix/monotonic-spectral-segment-index`](https://github.com/nanotech-empa/aiida-itensor-spin/tree/fix/monotonic-spectral-segment-index).
  It was not installed into the running production environment.
- Core fix commit `096f1012234b9e90b4a85167e5833d6d34b7c54d` was preserved
  privately as a patch and a verified Git bundle in
  [`maintenance/restart-fix-snapshots`](https://github.com/nanotech-empa/aiida-itensor-spin/tree/6ba7099bc828e92a1baaa4f80c1a6ebc5f434caf/maintenance/restart-fix-snapshots).
  The bundle requires public upstream base
  `27d71c131c59943afa4e1ff58cdbf20d55442384`. This is a recovery archive,
  not publication of a stale PR into `aiidateam/aiida-core`, and the fix remains
  uninstalled. Historical v5 launchers were archived alongside it.
- The self-contained
  [L101 diagnostic snapshot](https://github.com/nanotech-empa/aiida-itensor-spin/tree/6ba7099bc828e92a1baaa4f80c1a6ebc5f434caf/results/L101/2026-10-08-paused-diagnostics)
  includes all 909 compact moment datasets, scalar metadata, six stored
  reference spectra, reconstruction/export scripts, the exact small-chain
  filter test source/logs, TSV/NPZ outputs, plots, checksums and the final
  `stop_record.json`. Large production GS/MPS checkpoints remain on Ritom;
  this is not an AiiDA database/profile backup.
- Focused pre-publication checks passed: 11 workflow contract tests, 50 Julia
  dense/QN bond-cap and continuation checks, and 19 app model/process/result/
  viewer tests. AiiDAlab discovery-root audits passed before and after app
  tests. Archive checksums passed. Whitespace in the checksum-pinned historical
  library/log copies was preserved intentionally rather than reformatted.
  These checks validate the changed software and preserved artifacts, not
  L101 physical accuracy, current-upstream core readiness or PR merge readiness.

### Checkpoint kernel benchmarks and L50 continuation (October 9)

The test environment is Docker Linux aarch64 on the user's Apple M2 Mac,
with eight visible CPU cores and 32 GB Docker RAM; the host has 64 GB.
It is not native macOS Julia. The user offered twelve cores, but the initial
comparison kept eight. Julia 1.12.6, ITensors 0.9.30 and ITensorMPS 0.4.1
were used without installing/upgrading packages. A battery interruption
stopped only the experimental controller; it resumed after the user found
the charger.

An isolated workflow worktree/branch `perf/single-task-kernels` contains the
single-step benchmark and Python/Julia drivers. Scripts and compact measured
results were committed and pushed through `1e785ee` (including host-power
qualification); deployment code is pinned
to `1ad9c3a6e2f06d8a897ec989ef8a78a6e04d46ee`. No production engine or
numerical inputs were changed. Evidence is under
`results/kernel-benchmarks/2026-10-09-local-l23/` in the workflow repository.

The shared physical fixture is the L23 central zz task 34 from source segment
UUID `7b8e354b-f9b6-4ea7-b0bb-8d512a5ebb01`, at vector 306/326, maximum
current bond 915, cutoff 1e-6 and no bond cap. Each configuration uses the
same saved GS and recurrence vectors, one full warmup, and three repetitions
of the identical existing apply/add/moment step. Fresh processes run
sequentially. Strided threading is held at one; block-thread tests hold BLAS
at one; BLAS tests disable block threading and use one Julia thread.

Median kernel seconds: serial 6.476; block threads 2/4/8 = 4.694/4.009/3.429;
BLAS threads 2/4/8 = 5.053/4.555/4.492. Eight block threads improve this
sample by 1.888x versus serial and 1.369x versus the existing two-thread mode.
Apply benefits more than addition. Candidate relative vector norm differences
are at most 3.83e-15, using explicit MPS subtraction at cutoff 1e-14; maximum
absolute moment difference is 1.67e-15. These are implementation-equivalence
diagnostics, not final-spectrum error bounds or an independent physics
reproduction. Load/compilation/writes are excluded from kernel medians.
Archived results explicitly record the early missing script-hash metadata and
the later metadata/warmup-option addition, with the measured kernel unchanged.
Host power mode/background load across the battery/charger transition were
not independently recorded; keep the local timing comparison preliminary.

**Hypothesis, not a measured result:** larger production bonds may benefit
more from threading, depending on symmetry-block sizes and decomposition cost.
L23 does not establish L50/L101 scaling or best whole-node task throughput.
The user recognized the small-case thread comparison as previously explored;
the new decisive experiment therefore uses a real large-bond checkpoint.

Code inspection of installed NDTensors 0.4.28 found that block-sparse
contractions select threaded algorithms, while block-sparse `eigen` and `svd`
iterate over blocks sequentially in `src/blocksparse/linearalgebra.jl`.
Therefore increasing Julia block threads does not itself parallelize the
sequence of block decompositions. BLAS threading may benefit their dense
kernels; this is why both modes are measured. Do not generalize this finding
to uninspected future library versions or claim eigendecomposition is the
measured dominant cost before profiling it separately.

The versioned `remote/engine/ITensor_libs/SpectralFunction.jl` function
`proj_highE` constructs a global MPS Krylov basis with repeated `apply(H, k)`
inside every site of every sweep, then performs global MPS Gram-Schmidt and
projection. This matches the inspected Gonçalo source snapshot. **Open
scientific review:** compare that construction and its cost with the local
effective-space energy truncation discussed in section III.B of
[Holzner et al.](https://arxiv.org/html/1101.5895v1#S3.SS2). A narrower requested
energy interval alone does not establish a cheaper valid recurrence; the
current filtering implementation may erase the gain. No production filtering
or energy-window change was made.

The user authorized multiple tests on one Daint node. Isolated deployment
`/ritom/scratch/cscs/cpi/goncalo/kernel_benchmark_20261009_1ad9c3a` was verified
against its input checksum manifest. The benchmark reads the completed L50
segment UUID `44ed04b9-1589-4781-ad8b-c81f83baef5c`, central task 226
(state 2, site 26, zz), with its roughly 4.7 GB progress file. Fixture
preparation on the compute node succeeded and reported actual maximum bond
7737. One normal node is exclusively allocated;
the test binds one process to eight cores and requests 128 GB memory and a
12-hour maximum. Scheduler job 5015465 was verified RUNNING on October 9.
Configurations run sequentially: existing block mode with two threads,
eight block threads, eight BLAS threads, four block threads, then serial.
Speedups use the two-thread reference. One real measured step per mode follows
a small QN warmup of the same capped implementation. This initial diagnostic
lacks repeat variability and may retain size-dependent first-use effects.
Numerical comparisons are separate and can also be costly. At the initial
launch update, no large-bond result was available; the partial results below
supersede that pending state.
The Julia-only driver completed its serial/two-block-thread/two-BLAS-thread
synthetic smoke grid successfully (candidate vector differences at most
1.22e-15) and started the real two-thread L50 step. The synthetic smoke timing
is not production-performance evidence.

**Partial results verified October 9, approximately 23:40 Europe/Rome:** two
block threads completed the real step in 2165.198 seconds (36.09 minutes);
eight completed in 1752.880 seconds (29.21 minutes), a 1.235x speedup or
19.04% time reduction with four times the threads. Apply took
1390.784/1059.631 seconds, addition 724.886/662.658 seconds, moments
49.529/30.591 seconds (two/eight threads). Representative writes took about
2.5 seconds. Addition benefits much less than apply and remains costly.
The input is at vector 325/720; both outputs have max bond 7659 and maximum
discarded weight 9.99896807434797e-9. Comparison reported zero relative vector
norm residual and zero absolute moment residual; the vector comparison uses
MPS subtraction with cutoff 1e-14, so this means no detected difference by
that metric, not a bitwise-identity proof. The one-sample/small-warmup caveats
remain. Different hardware and inputs mean the Mac L23 versus Daint L50
speedup difference cannot be attributed solely to bond size.

BLAS eight-thread mode was then RUNNING; four-block-thread and serial modes
remained scheduled. Benchmark 5015465 and production L50 5015469 both remained
RUNNING, with no benchmark stderr output. Compact partial evidence was
committed and pushed as workflow commit `342cf3b`, under
`results/kernel-benchmarks/2026-10-09-daint-l50/`; the large vectors remain
in the isolated Daint results directory. Wait for the remaining modes and
repeat promising cases before changing production thread policy.

L101 parent UUID `442684f2-65b4-486b-8fbd-f9fdd31669a0` remains Killed.
L50 segment UUID `44ed04b9-1589-4781-ad8b-c81f83baef5c` completed on Slurm
and was successfully retrieved/parsed by AiiDA (exit 0). Its saved status was
288/300 tasks and 211406/216000 aggregate recurrence units. AiiDA initially
showed a stale scheduler check; its daemon/broker were healthy and a narrowly
targeted supported play request was processed, after which retrieval and
automatic continuation advanced. No global repair, state rewriting or daemon
restart was performed. The new L50 segment UUID is
`765c5da8-a151-42f6-8f12-ea01251b8a03`, scheduler job 5015469 verified RUNNING
on two nodes; the parent/adaptive workchains remain active and unpaused.

**October 9 shutdown handoff:** the user plans to switch off the Mac after
the train trip and inspect the Daint benchmark on October 10. A local process
check found no Julia or benchmark controller still running. Benchmark job
5015465 and current L50 job 5015469 were both RUNNING on Slurm; they continue
without the Mac or an open SSH connection. The standalone benchmark handles
its remaining configurations and writes results remotely. L50's current
segment also continues, but retrieval and submission of a later segment
depend on the local AiiDA daemon and will wait while Docker is off. On return,
start Docker, verify the daemon and SSH access, inspect both scheduler jobs
and AiiDA states, then retrieve the benchmark outputs before interpreting
thread scaling. Do not restart the benchmark merely because the local
container was stopped, and do not resume L101.

### Completed BLAS result and repeated/concurrent confirmation (October 10)

Initial benchmark job 5015465 completed with Slurm exit 0:0 at 02:08:33
Europe/Rome, after 3:59:44 elapsed. This supersedes the October 9 pending
BLAS/remaining-mode state. All five configurations and comparisons completed,
with empty benchmark stderr. Kernel seconds on the same saved L50 step:
block 2 = 2165.198; block 8 = 1752.880; **BLAS 8 = 611.495**; block 4 =
2000.959; serial = 3231.187. BLAS 8 (one Julia thread, Strided one, threaded
blocks disabled) is fastest among these tested modes: **3.541x** versus the
existing block-2 mode, 71.76% less kernel time. Apply drops from
1390.784 to 431.492 seconds and addition from 724.886 to 167.573 seconds.
BLAS relative vector residual is 5.804e-15 and absolute moment residual
1.998e-15; all outputs have max bond 7659. The one-real-step/small-warmup
limitation remains: this is promising implementation evidence, not an
established production speedup or final spectral error bound. Slurm reported
MaxRSS 38957.50M for the benchmark driver step; do not multiply this into an
accepted concurrent-memory budget without measuring. Complete compact evidence
was pushed as workflow commit `4961287`, under
`results/kernel-benchmarks/2026-10-10-daint-l50-complete/`.

L50 parent/adaptive workchains remained active and unpaused at approximately
08:09 Europe/Rome. Current segment UUID
`765c5da8-a151-42f6-8f12-ea01251b8a03`, job 5015469, was RUNNING on two
nodes after about ten hours. The live saved status was 288/300 completed
tasks and 211480/216000 aggregate checkpoint units. Latest worker logs showed
the twelve central tasks at 337–358/720, with last iterations taking 43–55
minutes. Checkpoint aggregates can lag the log's completed iterations; do not
equate a fixed completed-task count with no progress. Some tasks now reach
cap 8000; an observed discarded weight 1.4856580910430146e-8 exceeds the
requested 1e-8 cutoff, documenting that the cap can relax the truncation
target. This is not an estimate of final spectral error. Worker stderr files
were empty. Production still uses block-2 mode; no runtime/input changes
were made in response to the benchmark.

The user explicitly requested proceeding because these tests are important.
Workflow commit `558e1df497605d1a8fe8d15695818ef18dfc5955` adds full physical
warmup, three repetitions of the same saved step for isolated BLAS 8 and
block 2, and six simultaneous BLAS 8 replicas with two repetitions each.
This tests contention at the six-active-workers-per-node scale of the current
L50 tail. Replicas share the same checkpoint; this is not the heterogeneous
production channel/state mix and does not advance the recurrence. A readiness
barrier releases measurement after all workers finish full warmup. Metadata
records CPU affinity, per-process peak RSS before final result export,
measurement wall windows and separate kernel timers. All workers' moments
are compared; workers 1/6 receive full vector comparisons. Comparisons may
use BLAS 8, recorded explicitly, with the same subtraction formula/cutoff.

Isolated deployment
`/ritom/scratch/cscs/cpi/goncalo/kernel_confirm_20261010_558e1df` was verified
against code checksums and both original input fixture hashes. Confirmation
job **5019606** was submitted and verified RUNNING. It requests one normal
node, six tasks x eight CPU cores, 384 GB memory and an eight-hour maximum;
each step requests 64 GB. This conservative measurement allocation is not a
production memory recommendation. Small concurrent smoke checks precede
physical timing; the initial six steps were observed running simultaneously
with eight CPUs and 64 GB each, no GPU request. No packages were installed,
no local Mac kernels launched and no production workchains modified. Retrieve
isolated/concurrent/repeated-baseline results and Slurm accounting, verify
affinities and variability, then prepare any production policy change through
supported continuation inputs rather than rewriting stored inputs.

The concurrent smoke subsequently passed: six CPU-affinity sets were disjoint
(`0-7`, `8-15`, `16-23`, `24-31`, `32-39`, `40-47`), all moment residuals
against the isolated smoke were zero, and the sampled full-vector comparison
reported zero residual. The first full physical BLAS-8 warmup then started.
The smoke's subsecond throughput is not performance evidence. Production
worker host headers independently confirmed six ranks on each of the two
current L50 nodes; this was not inferred just from the ten-process-per-node
allocation ceiling.

### Completed confirmation and ineffective first OOM backoff (October 11)

Supersedes the pending confirmation state above: job 5019606 completed with
Slurm exit 0:0, elapsed 4:08:32. Three full-warmup repetitions of the same
saved L50 recurrence step gave block-2 median 2166.436 s and BLAS-8 median
599.768 s: **3.612x**. Relative vector residual was 5.742e-15 and absolute
moment residual 1.998e-15. Six simultaneous BLAS-8 replicas had disjoint
CPU affinities and worker medians 774.295–802.467 s (1.291–1.338x slowdown
versus isolated). Moments matched exactly for all six; sampled full-vector
comparisons of workers 1 and 6 also matched exactly. Measurement-window
throughput including GC and representative writes was 26.805 steps/hour,
74.99% of ideal independent-worker throughput. Identical replicas and repeated
saved steps do not validate the heterogeneous case mix, advancing recurrence,
or final spectra. Per-worker pre-export VmHWM was about 41.8–42.1 GiB;
summing individual peaks is not simultaneous node memory. The benchmark used
384 GiB and does not validate six workers within production's 256 GiB.
Compact evidence, logs, source/fixture manifests and Slurm accounting are in
workflow branch `perf/single-task-kernels`,
`results/kernel-benchmarks/2026-10-11-daint-l50-confirmation/`.
At that October 11 checkpoint production remained block-2; no stored scientific
inputs were modified. This production status is superseded by the October 16–30
BLAS continuation above, while the benchmark results retain their original scope.

L50 adaptive UUID `db9ae06e-6246-4b65-a611-d58d7a42e264` retained 288/300
completed tasks and 211707/216000 aggregate vectors after segment UUID
`038f41d4-c064-429d-8901-bbb739769684`, job 5024541, failed with explicit
Slurm step **OUT_OF_MEMORY**. Allocation elapsed 32:58; step elapsed 31:53.
MaxRSS 47447808K describes the maximum task, not aggregate node usage.
AiiDA CalcJob exit 0 reflects parsed checkpoint/diagnostics, not successful
Slurm execution. The adaptive workchain paused for inspection, applied
resource backoff 10 to 7 processes/node, then was externally resumed on
October 11 at 10:20 UTC. We did not play or modify it in this diagnosis.
New segment UUID `28e6e0e8-f0cc-4f51-ac4f-e7bead6f3e13`, job 5028063,
was RUNNING when inspected at about 10:28 UTC; adaptive workchain unpaused.

**Verified resource-policy defect:** the first backoff lowers the nominal
processes-per-node capacity but leaves 12 workers on 2 nodes. Actual host
headers show six workers per node in both attempts, with unchanged 262144 MiB
(256 GiB) per-node RAM. Therefore that retry does not reduce actual memory
pressure by spreading workers. A 4-process/node ceiling would yield 3 nodes,
4 workers/node; this is a proposed mitigation, not an applied or validated
change. The workflow currently derives backoff from nominal capacity rather
than actual worker density. Fix the policy with a regression case for this
12-worker/2-node layout, and use supported continuation inputs for any
resource change; do not rewrite immutable nodes or silently alter physics.
The compact OOM script, stderr and saved status are archived beside the
confirmation results. L101 remains terminated.

### Cumulative L101 solved-task times at selected sites (October 10)

At the user's request, examined sites 1/10/20/30 in the preserved current L101
snapshot, not a different historical GS. All 36 task outputs (three states x
three channels per site) are complete at 1474 vectors, block-sparse mode with
two Julia threads, GS hash
`af0ca9dd645a1884c3eee6351f2f92c83f25aed098bf62b19fdd3f28cddbb16b`.
**Timing pitfall:** final `task_seconds` records only the last task invocation,
not cumulative time through restarts; one site-10 task shows about 138 seconds
in that field but about 14 hours of recorded cumulative work.

Reconstruction followed immutable resume ancestry from latest complete segment
UUID `4b4117de-7c29-4a5b-a1fe-78f438c854eb` to initial segment UUID
`f33f136d-12b5-4e9c-9477-f0331be45c16`, selected the manifests for these
task IDs, and parsed 114 invocations. Final logged timers match all 36 final
JLD2 metadata records; identities, shared GS, target and resumed checkpoint
bounds were verified. A single-task worker terminal elapsed timer is used
when present; a completed task invocation otherwise uses its task timer.
Interrupted invocations lacking a terminal timer use last logged recurrence
elapsed, giving a lower bound. Queue/startup outside the worker timer are
excluded and replayed work after interruption is included.

Mean recorded active hours per task, min–max across nine tasks:
site 1 **1.693 (1.418–2.132)**; site 10 **13.045 (7.794–17.822)**;
site 20 **19.570 (11.785–27.477)**; site 30 **21.718 (13.050–31.012)**.
All site-1/10 invocations have terminal timers. Four tasks each at sites
20/30 have interrupted invocations with incomplete timing; consequently
those means and ranges may understate true active runtime. These are worker
wall times, not CPU-core-hour totals or end-to-end queued completion times.
Changing worker counts and node loads across the history, retries and lower
bounds prevent interpreting them as a pure site-position scaling law or
predicting BLAS8 timings from them.

Per-state/channel CSV, raw scalar metadata, ancestry, contributing invocation
records and reproducible extraction scripts were pushed through workflow
commit `ac83567`, in `results/L101/2026-10-10-site-timings/`. No MPS vectors
were loaded or scientific nodes changed; L101 remains Killed. Historical
interrupted attempts sometimes replayed unsaved iterations; that is counted as
consumed work and is not evidence that the current intentional safe-stop path
fails to save progress.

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

**Historical September 17 contract, superseded for the installed October 8
stack:** the WorkChain exposed chain length, impurity_site, and random seed;
working-case couplings, temperature, frequency range, smearing and DMRG/
Chebyshev controls were fixed while awaiting review of their public contract.
The installed October 8 model adapters and app now expose those controls,
including general site spins/bond couplings and mixed-spin sector selection.
That implementation status does not imply Gonçalo has accepted the physical
and expert-numerical input contract. Threading and resources are numerical
controls, and their present choices still need case-specific benchmarks.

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
- The large-bond grid, repeated/six-worker confirmation and advancing L50 BLAS
  continuation are complete. Keep the 3.61x saved-step speedup separate from
  whole-production throughput and scheduler elapsed time. Broader workloads and
  worker densities need their own validation.
- Fix the generic OOM-backoff defect: lowering nominal capacity from 10 to 7
  left six actual workers/node. Completed L50 used a separately validated
  three-worker/node continuation; that mitigation is not a general policy fix.
- Keep current L101 terminated pending Gonçalo review of the full-bandwidth cost,
  provisional 3 meV reconstruction, position-dependent kernel width and
  negative intensities. Preserve its distinct current GS and immutable
  checkpoint state; do not resume merely because the saved progress fraction
  is high. The September maintenance-monitoring plan and temporary October 8
  pause are superseded by the explicit final termination decision.
- Review the now-published bond-cap implementation and companion app/viewer
  changes through focused PRs when requested. The diagnostic/core archives
  preserve work but are not merged into default branches. Refresh the core
  fix against upstream before proposing its PR.
- Review the completed L50 spectrum, cap-limited truncation and scientific
  acceptance with Gonçalo. Preserve its retrieved results and immutable remote
  checkpoints; task completion is not proof of final spectral accuracy.
- Decide integration of the parallel BLAS/general-graph backend branches and the
  app feature branch; complete modern-runtime and real production-submission
  qualification before advertising general graph/Hubbard production support.
- Converge the 26-orbital Hubbard paper case under an explicitly approved resource
  plan, verify S² assignments and then compare paper/proposed MPS orderings at
  matched accuracy. Local excitation spectra, Hubbard GUI checkpoint resume and
  production submission remain open.
- For large cases, choose user ceilings and let the CalcFunction derive actual
  workers and subsequent reduced allocations; select generous internal segment
  lengths so startup and checkpoint overhead are negligible.
- Benchmark checkpoint cadence and consider a dynamic task queue or timing-aware
  assignment to reduce tail imbalance.
- Resume GPU work only with an ITensor/CUDA design that demonstrably moves the
  dominant tensor contractions to GPU and validates Float64 correctness against
  the CPU reference.
- The submission/result app is now installed, superseding the earlier plan
  to build it later. Review the exposed physical/numerical contract with
  Gonçalo and review its now-published cap and viewer changes.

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

- 2026-12-02 — [Model app release and scope of the solver lock](#december-2-model-app-release-and-scope-of-the-solver-lock).

- **2026-11-18:** Reconciled public backend source and non-editable source-capsule preparation with the frozen Julia environment; retained the Daint installation-task and fresh-native-acceptance boundary without resuming research.

- **2026-11-16:** Recorded reuse of the exact committed Julia Project/Manifest for successful Tigu x86_64 preparation/imports and architecture-specific Block2 dependencies. Cross-linked maintained setup owners; no new solver, numerical test or paused research continuation.
- **2026-11-14:** Complete general-spin/Hubbard Model app/backend integrated; tiny ED/DMRG/M06/M07 actualGUI/native cases closed with limits. Old paused research remains protected. Earlier dated science retains its original source identity; no test was rerun by this memory update.

- **2026-11-04:** Recorded the canonical full-page results fix, verified app/skill
  squash merges and task-branch cleanup, rechecked published spin/Hubbard heads,
  and prepared the one-instance consolidation boundary and L50 data handoff.
- **2026-10-30:** Verified L50 completion/results and Recovered display; retained
  all intentionally paused predecessors; recorded the targeted parent recovery
  with unproven broker-loss cause, spin/Hubbard integration and its independent
  small-system validation, failed 26-site pilot, exact published branch heads,
  remaining compatibility/merge decisions, newly pushed BLAS source and safe
  archival copies of previously unpublished historical launchers.
- **2026-10-11:** Retrieved complete full-warmup and six-worker confirmation
  (BLAS 8 about 3.61x), archived compact evidence and accounting, confirmed
  L50 Slurm OOM with retained checkpoints and an active retry, and diagnosed
  nominal backoff that does not reduce actual worker density.
- **2026-10-10:** Retrieved and published the completed five-mode Daint
  comparison (BLAS 8 about 3.54x faster on the saved L50 step), verified
  continued slow L50 progress and binding-cap diagnostics, and launched
  user-authorized repeated/full-warmup and six-worker contention confirmation.
- **2026-10-09:** Published isolated kernel benchmarks and local L23 timing/
  equivalence evidence, recorded Docker Mac resources and battery-safe resume,
  launched the real high-bond L50 test on Daint, and verified L50 retrieval and
  automatic continuation while keeping L101 terminated. Large-bond performance
  remains an open measurement.
- **2026-10-08:** Recorded the distinct current L101 identity, expensive
  central-task tail, initial pause and explicit final termination; verified preserved checkpoints,
  small-chain filtering check and provisional 3 meV whole-chain reconstruction;
  documented unresolved negative intensities and Gaussian-width semantics;
  audited and then published deployed bond-cap/app changes, scientific
  diagnostic snapshots and isolated restart-fix backups under user authority
  to protect against container loss; retained older L101 inventories as historical.
- **2026-09-17:** Added v5/v6 recovery and latest L11 acceptance; recorded the
  completed L23 comparison, seed/GS caveats, verified private publication and
  planned Mac test; corrected overoptimistic concurrency/timing assumptions;
  preserved the L101 Ritom handoff and reverified the old parent's killed state.
- **2026-09-02:** Created the dedicated spin-chain topic; recorded the corrected
  Chebyshev convention, private repository, adaptive AiiDA design, successful
  two-segment L=11 validation, resource semantics, failed short-segment and
  legacy large-run lessons, and open physics/performance work.
