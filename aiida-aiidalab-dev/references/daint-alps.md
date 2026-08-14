# Daint and ALPS Operational Notes

## Codes and Wrappers

- This reference covers remote Daint/ALPS codes only. For fast calculations
  executed inside the AiiDAlab container, use
  `references/local-development-codes.md`. Do not reuse Daint wrapper paths,
  uenv prepend text, or architecture-specific binaries for `localhost` codes.
- SSH access to `daint.alps.cscs.ch` and other needed external computers is usually available from the AiiDAlab docker instance used for development. Verify access from the current container before assuming it works.
- Use explicit suffixes for experimental codes, e.g. `-skew`, to avoid confusing them with production wrappers.
- Verify each AiiDA code with `verdi code show` and `verdi code test`.
- Smoke-test wrappers directly on Daint with the intended uenv and view before submitting from AiiDA.
- If a new code or wrapper should become reproducible for future instances, update the corresponding setup/config repositories, typically `aiidalab-empa-setup` and `aiidalab-alps-files`.

## Scheduler Hygiene

- If a CalcJob crashes on the remote side but AiiDA still shows it as waiting/running, check both AiiDA and Slurm.
- Killing an AiiDA process with force can orphan the Slurm job. Verify with `squeue` and cancel orphaned jobs deliberately.
- Record scheduler job names/IDs in local notes, but do not put them in durable PR evidence unless needed for debugging context.

## uenv Pattern

Keep the prepend text and wrapper path reviewable. Any change to MPI environment, uenv, view, or executable path can change scientific/runtime behavior and should be discussed before patching.

If the deployed uenv does not yet contain a required CLI, a temporary source
override may be used only on an explicitly experimental code:

- pin the exact tested commit rather than silently following a branch;
- state which released uenv version fails because the CLI is absent and which
  source commit works;
- smoke-test the pinned module inside the intended uenv and verify the AiiDA
  code with `verdi code test`;
- keep the setup PR draft and replace the override with the first released
  package version containing the CLI before production.
