# Applications, compatibility, and workflow guidance

## Upgrades and old results

- Record exact versions before and after an upgrade.
- App plugins may not update with the app. Use supported app management, not arbitrary `pip install --upgrade`.
- “App incompatible” is a signal, not a diagnosis; capture dependency evidence.
- Do not equate a broken result panel with data loss.
- Refresh resources or select codes manually only when supported by the current app.
- A temporary downgrade requires an exact known-working version and preservation of the current error report; avoid hybrid environments.

## Workflow triage

- Ask for the scientific objective before choosing an app.
- Periodic nanoribbon energy/spin comparisons may require the Nanoribbons/QE path with k-point sampling; a CP2K surface workflow without required k points is not equivalent.
- Verify current prerequisites for Raman, STM/STS, AFM, PDOS, Bader, orbital, unfolding, and adsorption workflows.
- “Structure as is” must be scientifically justified, not used merely to bypass relaxation.
- Do not decode an exit integer without process class and report.
- Do not copy nodes, tasks, walltime, or k-pool settings from unrelated systems.

## Scientific guardrail

Explain options and prepare inputs, but require expert confirmation before changing spin, charge, periodicity, k points, smearing, convergence, gas/substrate models, energy-comparison methodology, reuse of partial workflows, or expensive submission.

## Bug reports

Prefer the app's bug-report facility when it captures traceback and environment. Remove identifiers and secrets. Include reproduction, versions, process UUID when shareable, and whether a prior version works.
