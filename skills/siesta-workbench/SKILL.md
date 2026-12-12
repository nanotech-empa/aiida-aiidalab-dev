---
name: siesta-workbench
description: Prepare a SIESTA single-point or geometry optimization in AiiDAlab, including per-site initial spin and fixed atoms, or diagnose an interrupted SIESTA relaxation.
---

Open the installed SIESTA workbench (`open_app` workflow `workbench`). On the submission page use `app_get_state` to identify the structure and current controls. Load a requested stored structure by UUID through the database importer. Recheck the visible formula, unit cell and site order before reusing atom selections. Select the protocol first because it can change the computational resources. Choose the SIESTA code on the intended computer and review the pseudopotential family, XC functional and basis in the native form.

Use the current form revision for each group of draft edits. For a fixed-geometry single point choose **No relax**. For fixed atoms in a relaxation, select the one-based unit-cell indices, then **Fix selected atoms**. For collinear spin, enable **Spin Polarized**, enter the moment in μB and apply **Assign to selection** to each set of sites. With explicit assignments the other sites start at zero. **Use SIESTA defaults** restores automatic initialization. These are starting guesses. Use reported spin populations to discuss the final state. A geometry edit can invalidate site assignments. Inspect the returned state for a pending reselection.

Preview the generated FDF and review code, MPI tasks, threads, walltime, basis and mesh before using the notebook submission button. A draft can exist without an AiiDA process. Take the UUID from the actual submission or Calculation History.

For an interrupted `siesta.recovery` WorkChain, inspect the parent and failed child. The latest complete XV supplies the geometry. A compatible DM from that attempt or an earlier attempt of the same optimization can seed a fresh SCF. Report the two source calculations separately. Five automatic walltime resubmissions are available by default. At exhaustion an explicit play permits one further attempt. An unhandled failure pauses immediately. Read the recorded pause reason and what play will do. If changed inputs or a new geometry are needed, prepare a new calculation from the selected structure.
