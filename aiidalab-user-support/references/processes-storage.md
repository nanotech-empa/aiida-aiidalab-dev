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
