# Daint and ALPS Operational Notes

## SSH Authentication Recovery

- Use `ssh daint.alps.cscs.ch` as the canonical login command. Treat
  `ssh daint` only as an optional local alias. If the latter reports
  `Could not resolve hostname daint`, retry the canonical hostname; this is
  alias resolution, not evidence of expired CSCS authentication.
- If a previously working CSCS/Daint SSH connection suddenly fails, especially
  with an `ela.cscs.ch` public-key rejection, assume first that the user's CSCS
  authentication needs renewal or reset. The AI user reports this is the cause
  in roughly 90% of such cases.
- Report the authentication error and ask the AI user to verify, renew, or
  reset their CSCS authentication. After confirmation, retry the normal
  configured SSH command.
- Do not manipulate `ssh-agent`, add private keys, try alternate identities,
  rewrite SSH configuration, or probe unusual connection paths unless the AI
  user explicitly requests SSH troubleshooting.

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

## Checkpointed work and maintenance deadlines

- Track completed task files and per-task recurrence progress separately. A
  constant unfinished-task count can hide genuine iteration progress or a
  restart defect; inspect saved iteration numbers and explicit resume messages
  before scaling or claiming successful continuation. Batch checks at a
  reasonable cadence rather than repeatedly polling the scheduler.
- Read small atomic status/summary files and worker-log tails for routine
  progress; avoid loading large live JLD2/MPS checkpoints just to count steps.
  Distinguish checkpointed steps from newer progress logged in memory. A count
  reported as aggregate work must not be multiplied by the worker count again.
- For parallel unfinished tasks, estimate remaining compute time from the
  slowest `remaining_steps * recent_seconds_per_step`, rather than the sum
  across simultaneous workers or the overall completed percentage. Report
  queue delays, compilation/startup, bounded segments, collection and retrieval
  separately. Confirm automatic repacking as tasks finish; fewer remaining
  tasks can reduce the next allocation's node count.
- Before a known shutdown, budget for the slowest task, initialization,
  checkpointing, collection and AiiDA retrieval. A shorter partition walltime
  is not evidence that a run fits. Check the workflow's segment/node-hour
  limits: a one-segment budget will stop rather than automatically continue.
  Verify scheduler deadline syntax/timezone and the actual generated script.
- A continuation after a budget stop must use supported WorkChain inputs and
  immutable parent state; do not rewrite stored inputs or process internals.
  Report a successful separate continuation separately from the status of the
  original full workflow. A scheduler completion is not yet successful AiiDA
  parsing/retrieval or scientific agreement with a reference.

## Scratch migration and resource definitions

- Updating a Computer workdir does not relocate existing RemoteData, runtime
  environments, uenv repositories or checkpoint paths. Inventory and verify a
  destination snapshot, then use a new supported continuation from that state.
  Preserve configured computer labels when updating the shared definitions;
  use distinct labels for explicitly isolated experimental registrations.
- Inspect setup-app Apply actions before applying configuration changes around
  isolated computers/codes: entries absent from a config can be disabled,
  hidden or relabelled. A configuration PR merge is not proof that the local
  AiiDA definitions or historical paths have changed.
- Keep configured memory requests distinct from measured physical node RAM and
  usable process memory. Do not infer uniform hardware capacity from a billing
  TRES value, one exceptional node, or an AiiDA default.

## uenv Pattern

### Legacy Python 3.9 uenv set

Use these commands on Daint for the preserved Python 3.9 deployment with
QE 7.4. Use the latest agreed catalog for the modern stack.
[Pinned legacy catalog](https://github.com/nanotech-empa/aiidalab-alps-files/blob/c07b336b2e72dc2f1f302c80315eb1af02d67749/config.yml)

```bash
uenv image pull cp2k/2024.3:v2
uenv image pull service::cp2k-spm-tools/1.5.0:1658742098
uenv image pull quantumespresso/v7.4:v2
uenv image pull service::critic2/1.2:1952527021
uenv image pull service::ppafm/0.4.0:1829383183
uenv image pull service::cubehandler/0.1.0:1771514270
uenv image ls
```

The QE image also supplies Wannier90. The Critic2 uenv supplies Critic2,
Python 3.9.13 for PythonJob and Phonopy. Loading and listing images verifies
availability; perform Code registration and execution checks separately.

### Selecting a variant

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
