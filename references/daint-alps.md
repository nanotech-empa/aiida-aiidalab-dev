# Daint and ALPS Operational Notes

## Codes and Wrappers

- Use explicit suffixes for experimental codes, e.g. `-skew`, to avoid confusing them with production wrappers.
- Verify each AiiDA code with `verdi code show` and `verdi code test`.
- Smoke-test wrappers directly on Daint with the intended uenv and view before submitting from AiiDA.

## Scheduler Hygiene

- If a CalcJob crashes on the remote side but AiiDA still shows it as waiting/running, check both AiiDA and Slurm.
- Killing an AiiDA process with force can orphan the Slurm job. Verify with `squeue` and cancel orphaned jobs deliberately.
- Record scheduler job names/IDs in local notes, but do not put them in durable PR evidence unless needed for debugging context.

## uenv Pattern

Keep the prepend text and wrapper path reviewable. Any change to MPI environment, uenv, view, or executable path can change scientific/runtime behavior and should be discussed before patching.
