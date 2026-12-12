---
name: siesta-neb
description: Prepare or interpret a native SIESTA/FLOS nudged elastic band in AiiDAlab, including walltime restarts, force convergence and forward/reverse sampled barrier stability.
---

Choose the SIESTA app and workflow `neb`. The replica editor comes from Empa Surfaces. SIESTA and FLOS evaluate the path. Load the initial endpoint in the main viewer for shared electronic settings, spin and constraints. Preserve site order, kinds, cell, periodic boundaries and fixed positions across replicas. Cartesian interpolation follows the supplied coordinates. Inspect periodic crossings and possible collisions. Zero interpolated images per interval submits the explicit path when intermediate replicas are supplied.

For a result, open `neb_results` with the NEB WorkChain UUID. From History follow **Open selected SIESTA result**. Read the viewer's `app_get_state` for the displayed UUID, path, iteration, directional barriers (eV), maximum internal-image force (eV/Å) and stopping criterion. Inspect current process state separately if the page has been open during a running calculation. A highest-energy endpoint warrants particular care when interpreting a sampled activation barrier.

A confirmed walltime can resume from the last complete evaluated path whose image energies, forces and converged SCFs agree with the output. The new segment retains the climbing-image phase and starts fresh replica SCFs and optimizer state. The default allows five automatic resubmissions. At exhaustion, play permits one further attempt. The first unhandled failure pauses for inspection. With a missing or inconsistent checkpoint read the pause message before suggesting play, which can close the workchain without submitting another job.

A blank **Barrier tolerance (eV)** requires native force convergence for success. A positive tolerance also permits acceptance at walltime if both directional barriers are stable. For each profile use its highest image energy minus the initial or final energy respectively. Both max-minus-min ranges over the last three consecutive verified post-warmup profiles must fit the tolerance. The repeated restart geometry counts once. A changed electronic solution resets the comparison window.

Quote both barriers, units, available ranges and tolerance, and the maximum force. Identify force convergence or acceptance by barrier stability from the recorded status. A checkpoint on a running or paused path is provisional. For older native NEBs use the recorded output and identify missing convergence evidence.
