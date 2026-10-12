# Processes, storage, startup, and recovery

## Read-only baseline

```bash
df -h /home/jovyan
verdi status
verdi daemon status
verdi process list --all --limit 20
verdi process status <IDENTIFIER>
verdi process report <IDENTIFIER>
```

Use a PK only for transient local lookup; use the UUID in durable documentation.

## Symptom routing

### Server will not spawn

- Determine whether one user or everyone is affected.
- Check platform status and home storage before changing packages.
- Do not remove temporary files blindly. A July 2026 startup-cleanup bug was fixed upstream; it is not a general deletion recipe.
- Escalate platform-side spawn failures.

### Previously working container fails after stop/start

Check container logs for `ConfigurationVersionError` or a config version newer
than the startup runtime supports. Ask about recent venv/Conda/`uv run` or
development-core use. Read version markers as JSON without running a newer
`verdi` against the live home; config-loading commands can themselves upgrade
the file. A Python environment does not isolate configuration, storage or
daemon state. A running notebook can remain usable until restart exposes the
mismatch; do not infer data loss from that startup failure.

Before requesting approval for an alternate environment, explain this delayed
failure and its concrete isolation plan. Require a fresh command-scoped
`AIIDA_PATH`, verify the resolved directory, and use independent test storage
and broker/daemon state before any import, install hook or test collection.
Approval to create a venv does not authorize changes to the production profile.
The detailed procedure is in
[`aiida-aiidalab-dev/references/aiida-aiidalab-workflow.md`](https://github.com/nanotech-empa/aiida-aiidalab-dev/blob/main/aiida-aiidalab-dev/references/aiida-aiidalab-workflow.md).

For recovery, preserve the current config, inspect pre-upgrade backups, and
explain the proposed change before obtaining approval. Use supported config
downgrade tooling or restore a verified equivalent compatible backup. Never
blindly edit version markers, reset a profile, delete volumes or migrate the
scientific database for a config-only mismatch. After the authorized repair,
check container/server, storage, broker and daemon health using the production
runtime. Only an authorized restart verifies restart behavior.

See the anonymized October 5 incident in the shared
[platform living memory](https://github.com/nanotech-empa/aiida-aiidalab-dev/blob/main/aiida-aiidalab-dev/memory/topics/aiida-aiidalab-platform.md).

### Submission timeout, freeze, or duplicates

- Measure storage. Full or nearly full storage has caused task-send timeouts, database problems, and submission failures.
- A restart helped some instances with free space, but is not proof of a storage cause.
- Check daemon and broker state; do not repeatedly add workers.
- If identical workflows appear, stop submitting and escalate. Killing a child may prompt a parent workchain to create another child.

### Waiting for transport, upload, or submit

- Check SSH validity and computer configuration.
- Check live CSCS/Daint status.
- A process may reconnect after key renewal on its normal retry interval; do not kill it only because a key expired.
- `verdi process play` applies to paused processes. It cannot repair an invalid code/computer or a terminated process.
- Enumerate targets and obtain approval before `verdi process play -a`.

### Nonzero finish or missing result

- `Finished [0]` is successful process termination; other integers are process-specific.
- Inspect the tree and report of the deepest failed child.
- Separate remote completion from retrieval into AiiDA and rendering in an app.
- Recovering a completed remote geometry may be possible, but requires expert-assisted, case-specific handling.

## Storage safety

- Measure and identify content before deleting.
- Never delete `.aiida`, the AiiDA repository, unknown remote folders, notebooks, or calculation data as generic cleanup.
- Prefer platform storage tools and administrator assistance.
- Obtain approval for exact deletion targets and explain recoverability.

## Escalation bundle

Include timestamp/timezone, affected-user scope, versions, process UUID/class, process tree and report tail, daemon/status output, free-space summary, remote computer and scheduler ID, and exact prior actions/results.
