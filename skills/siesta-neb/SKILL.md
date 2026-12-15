---
name: siesta-neb
description: Prepare or interpret native SIESTA/FLOS NEB paths in AiiDAlab, distinguish their controls from CP2K, and assess walltime recovery, forces and barrier stability.
---

## Identify the engine

SIESTA and CP2K in Surfaces share an editor and the workflow name `neb`. Check the requested engine, the active app and any source process. If ambiguous, ask which engine to use. For CP2K use the Surfaces guide and its current controls. For a comparison explain both without changing the draft. For SIESTA use its app ID from `list_apps` with `open_app` workflow `neb`. If already on that page, read `app_get_state` directly.

## Prepare a SIESTA draft

Use the latest revision for each `app_update_draft`, `app_select_atoms` or `app_prepare_action`. Use only the fields and actions returned on this page. Read the resulting state after each change.

1. Set `neb_initial_pk` and `neb_final_pk` to stored StructureData PKs. For new structures, guide the user to click **From viewer** on the appropriate row to store each one. An import alone does not fill the row. Use `insert_after_initial` or the displayed intermediate insert actions for extra structures and fill the new PK fields in path order.
2. Set `neb_interpolated_images` per interval. With A supplied structures and M interpolated per interval, the total is `1 + (A - 1) * (M + 1)`. Seven total needs M = 5 for two endpoints, M = 2 for three supplied structures or M = 0 for seven explicit structures. Require at least one internal image. Check `context.siesta_neb.planned_images` when available. Verify site order, kinds, cell, periodic boundaries and Cartesian interpolation for collisions or periodic crossings.
3. Use `show_initial_replica` to load the first endpoint for the shared electronic settings, even for an unconstrained path. Check `context.siesta_neb.initial_in_viewer` when available. For fixed atoms select one-based sites, use `fix_selected` and check `context.fixed_sites_one_based`. Their coordinates must coincide in every supplied replica. Recheck selections after changing structures.
4. Choose protocol before code and resources. Use the displayed spring and force tolerance fields in eV/Å² and eV/Å. `neb_barrier_tol_ev` is text, empty by default. Check the visible settings with the user. Submission is through **Submit SIESTA NEB**.

## Explain SIESTA limits

- The NEB itself holds both endpoints fixed. Check whether each structure is already relaxed with the selected SIESTA settings. When the form offers `neb_relax_endpoints`, set it to true if the user requests both relaxations first. Explain that submission runs two extra fixed-cell CG relaxations in sequence with the NEB electronic settings, fixed atoms and force tolerance. Once both pass, the app interpolates through any supplied intermediate structures and starts NEB automatically. With the option off, use the supplied endpoints directly. If the field is absent, offer separate consistent relaxations. The CP2K field `neb.optimize_endpoints` belongs to Surfaces.
- For isolated molecules prepare the same orientation and center before interpolation. SIESTA does not automatically remove rigid motion. Avoid reflecting or permuting atoms during alignment. The camera controls only change the view.
- When available, `neb_optimizer` selects `cg` (default), `fire` or `lbfgs` for the moving replicas. With FIRE warn that FLOS 0.2.2 can hold atom 1 in place in an image where all atomic NEB forces are nonzero. `neb_climbing_after` controls the ordinary steps before climbing becomes eligible. Keep these options separate from endpoint relaxation.
- FLOS evaluates images sequentially. MPI ranks cooperate on each image. Do not divide resources into replica groups or set CP2K `NPROC_REP`. Check the executable before assuming OpenMP support. The tested ARM64 localhost SIESTA 5.4.2 build reports MPI only. Start a small NH₃ test with one MPI rank and one thread.
- SIESTA recovery uses its own checkpoints. The Surfaces fields `neb.restart_from`, `neb.replica_count` and `neb.replicas_per_group`, and the tool `review_neb_continuation`, apply to CP2K. Never switch engine to satisfy a missing option without the user's choice.

## Interpret a SIESTA result

For `siesta_app.neb`, inspect `endpoint_relaxations` for the two original PKs, relaxation processes and verified structure PKs. A paused preparation child needs inspection before a native NEB can start. Distinguish the parent from its `siesta.neb_recovery` child and report which one paused.

For a result, open `neb_results` with the NEB WorkChain UUID. From History follow **Open selected SIESTA result**. Read the viewer's `app_get_state` for the displayed UUID, path, iteration, directional barriers (eV), maximum internal-image force (eV/Å) and stopping criterion. Inspect current process state separately if the page has been open during a running calculation. A highest-energy endpoint warrants particular care when interpreting a sampled activation barrier.

A confirmed walltime can resume from the last complete evaluated path whose image energies, forces and converged SCFs agree with the output. The new segment retains the climbing-image phase and starts fresh replica SCFs and optimizer state. The default allows five automatic resubmissions. At exhaustion, play permits one further attempt. The first unhandled failure pauses for inspection. With a missing or inconsistent checkpoint read the pause message before suggesting play, which can close the workchain without submitting another job.

A blank **Barrier tolerance (eV)** requires native force convergence for success. A positive tolerance also permits acceptance at walltime if both directional barriers are stable. For each profile use its highest image energy minus the initial or final energy respectively. Both max-minus-min ranges over the last three consecutive verified post-warmup profiles must fit the tolerance. The repeated restart geometry counts once. A changed electronic solution resets the comparison window.

Quote both barriers, units, available ranges and tolerance, and the maximum force. Identify force convergence or acceptance by barrier stability from the recorded status. A checkpoint on a running or paused path is provisional. For older native NEBs use the recorded output and identify missing convergence evidence.
