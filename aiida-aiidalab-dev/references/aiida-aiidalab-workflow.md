# AiiDA and AiiDAlab Workflow

## Environment Checks

For real-instance testing, first collect:

- `sys.executable` and Python version from the same kernel/interpreter used by the app.
- Versions and import paths for `aiida`, `aiidalab`, `ipywidgets`, and the target packages.
- `pip check` before and after dependency changes.
- Current editable installs with `python -m pip show <package>`.
- Confirm that the environment satisfies the general Python >=3.12 and `aiida-core` >=2.8 floors, or identify the exact maintainer-approved compatibility exception, then record AiiDAlab, ipywidgets, and the relevant app/plugin versions.

Treat an environment below Python 3.12 or `aiida-core` 2.8 as unsupported unless a maintainer has explicitly approved a temporary compatibility window for the named branch or PR. Keep such an exception local to that work, test both the legacy and current interpreters, record its retirement condition, and do not generalize it to other repositories. Stop before installing if dependency conflicts are already serious or directly relevant.

## Broker and Process Control

Do not infer the broker from the AiiDA version. Run `verdi status` and inspect
the active profile. The verified AiiDA 2.9 instance on 2026-09-23 used RabbitMQ
3.10.25 successfully; another 2.9 profile may use `core.zeromq`.

After a successful `verdi process play`, the short-lived CLI client can emit
a `RabbitmqBroker ... was not closed explicitly` warning followed by a Python
logging error involving a missing `FileHandler`. If the command already says
that the play request was processed, verify the process state and daemon health
before diagnosing a failed resume. Treat this as client cleanup/logging noise,
not as evidence that RabbitMQ, the daemon, or the resumed workflow failed.

## Restart and Pause Policy

AiiDA 2.8 adds `BaseRestartWorkChain.on_unhandled_failure` and
`pause_on_max_iterations`, but does not enable the desired behavior merely
because core was upgraded. An unset unhandled-failure policy aborts, and the
max-iteration pause is opt-in.

When an app wants `restart_and_pause` plus pause on exhausted iterations, set
those values on every populated restart-workchain namespace after all selected
property-plugin builders have been assembled. Preserve explicitly supplied
values so later UI or caller-level overrides remain possible. Validate the
actual submitted builder and deliberately interrupt a small local child
calculation; a specification-level port check alone does not prove pause and
resume behavior.

## Read-only inspection authorization

The AI user grants standing task-level authorization for direct, non-mutating
inspection of locations that the current environment already permits reading.
Proceed without asking whether to run commands such as `rg`, `git status`,
`git diff`, `git log`, `git show`, `git grep`, `cat`, `head`, `tail`,
`ls`, `find`, `file`, `stat`, and `wc`. This authorization applies only
when the command has no write redirection, in-place option, mutating downstream
command, executable preprocessor, command substitution, or other side effect.

This standing authorization does not bypass the host sandbox. When an AiiDAlab
instance requires escalation even for reads, request and persist a narrowly
scoped prefix for the exact read-only command family. A new container or
installation may require these local approvals once even though this skill
already records the policy.

For routine AiiDA inspection, safe reusable prefixes include:

```text
verdi process show
verdi process list
verdi process report
verdi node show
verdi node attributes
verdi node repo ls
verdi node repo cat
verdi code show
verdi computer show
```

Add another exact prefix only after checking that the subcommand is
non-mutating. Never approve broad prefixes such as `verdi`, `verdi process`,
or `verdi node`: those command groups also expose mutating or destructive
operations.

## Installs

After an editable install, verify not only the imported module path but also
the metadata source selected from the checkout. An ignored in-tree
`*.egg-info` can shadow a newly installed `.dist-info` for
`importlib.metadata`, leaving stale `Requires-Python` or `Requires-Dist` values.
When that exact mismatch is observed, regenerate the project egg-info with the
repository's packaging command and reassert the metadata source and constraints;
do not infer success from `pip install` output alone.

Use the instance Python:

```bash
python -m pip install -e .
```

Use extras only when required by the tested feature. Prefer minimal dependency changes, and avoid loosening unrelated pins.

Do not add test environments or constraints for Python <3.12 or `aiida-core` <2.8 unless the named branch or PR has an explicit temporary compatibility requirement. In that case, test only the required legacy/current boundary and record when the exception can be removed. Discuss other requirement changes before implementing them when they raise AiiDAlab, ipywidgets, or plugin/app minimums, and identify the connected repositories that must be checked.

## AiiDA ORM object lifetime and threaded access

Treat loaded AiiDA `Node` objects as short-lived, operation-local, and
thread-confined. Long-lived application state stores an identifier or plain
serialized data, never a live ORM node. Load the node immediately before the
operation that needs it and stop retaining that instance when the operation
finishes. A later callback, refresh, timer, request, or widget action loads a
fresh instance rather than reusing one kept in an attribute, global, cache, or
closure.

```python
# Wrong: a long-lived widget retains a live ORM instance.
self.node = load_node(node_uuid)

# Correct: retain the identifier and load only inside the immediate action.
self.node_uuid = node_uuid

def render(self):
    node = load_node(self.node_uuid)
    return render_node(node)
```

The same lifetime rule becomes mandatory at a thread boundary. A worker must
receive an identifier or plain serialized input, call `load_node` inside that
worker, use the resulting ORM instance only there, and return an identifier or
plain data. Do not capture a node loaded by the caller in a threaded closure,
place a live node on a cross-thread queue, or return a live node for another
thread to use. If the caller needs the node after the future completes, it
loads a fresh instance in its own thread.

```python
# Wrong: `node` crosses from the calling thread into the worker.
node = load_node(node_uuid)
future = executor.submit(analyze, node)

# Correct: only an identifier crosses the boundary.
def analyze_in_worker(identifier):
    node = load_node(identifier)
    return {"uuid": str(node.uuid), "result": analyze(node)}

future = executor.submit(analyze_in_worker, node_uuid)
```

Apply the same rule to nodes reached through links, outputs, groups, or query
results: traverse and load them inside the immediate operation and the thread
that consumes them. Review `ThreadPoolExecutor`, worker queues, future
callbacks, timers, background widget handlers, long-lived service objects, and
application caches for retained, captured, returned, or shared ORM objects.

## AiiDA Provenance

- A WorkChain cannot take a WorkChain object as a normal input if the provenance connection must be a data node. Use stable data-node inputs, e.g. `RemoteData`, `Dict`, `StructureData`, `KpointsData`, and store external UUID strings only as metadata or `Str` inputs where appropriate.
- Do not rely on PKs outside the local session. Store UUIDs for user-facing persistence.
- Do not alter existing nodes. Submit new calculations/workflows.

## AiiDAlab Notebooks and Apps

- Keep submission and visualization responsibilities separate when workflows are heavy.
- Heavy scientific post-processing should run as an AiiDA CalcJob/WorkChain with a configured code, not in a viewer notebook.
- Viewer notebooks should load completed results and do light parsing/plotting only.
- Hide verbose logs in details/accordion areas, but keep warnings discoverable.
- When an app submits workflows from another repository, check both sides before finishing: GUI inputs/defaults and workflow inputs/outputs/provenance must agree.
- For `aiidalab-qe` property plugins, verify the host extension entry point and API before changing settings, workchains, result models, or viewers.
- AiiDAlab/Jupyter test runs can create numbered notebook copies such as `search-0.ipynb`, `submit-1.ipynb`, or `view-2.ipynb`. Treat these as generated artifacts unless they are demonstrably intentional. When uncertain, compare them with the tracked notebook; copies differing only in cell IDs, execution metadata, or outputs do not belong in commits or PRs.
- Treat every top-level directory under an AiiDAlab app-discovery root such as `/home/jovyan/apps` as a potential app. Never create logs, caches, temporary downloads, or helper directories there. Anchor runtime paths to the real app root derived from `Path(__file__).resolve()`, not the notebook server's current working directory, and give subprocesses an explicit app-root `cwd` when they use relative resources.
- Pytest imports test modules during collection, so every top-level `mkdir`, `open`, logger initialization, subprocess launch, and external call is a real side effect even if collection later fails. Keep test-module imports side-effect free; use fixtures such as `tmp_path`, and never construct a runtime path from `Path.cwd().parent`.
- In a real checkout below an AiiDAlab discovery root, run `scripts/audit_aiidalab_apps_root.py` immediately before and after pytest, including `--collect-only`. A successful focused test is insufficient if collection polluted the shared app root. Add a repository-local session/collection/finish guard when tests have previously polluted that root.
- Multiple Codex chats and notebook kernels share the same filesystem. Before changing a dirty checkout, inspect recent session activity and live processes. If an unexpected top-level app directory appears, first record `stat`, contents, open users, and process working directories; correlate its creation time with tool calls in the session logs. Remove or move only the exact confirmed artifact after preserving evidence.
- Some AiiDAlab Docker environments forbid the user namespaces required by the workspace patch helper and report `bwrap: No permissions to create a new namespace`. Once this exact environment limitation is confirmed, do not repeatedly retry the same helper. Use a narrowly scoped, assertion-guarded replacement through an available write mechanism, then inspect the diff and run `git diff --check`, compilation, and focused tests.
- When one widget code path must support ipywidgets 7 and 8, normalize version-dependent values at the boundary. In particular, `FileUpload.value` can be a mapping in ipywidgets 7 and a tuple/list of file records in ipywidgets 8. Keep the core logic version-neutral and comment the reason for the compatibility branch.
- Give placeholder dropdown entries an explicit sentinel value and explicitly initialize the dropdown to it. Before any external write, reject `None`, the empty string, and the sentinel so a missing experiment or collection cannot create a partial graph.
- If large notebook output makes the AiiDAlab page jump into a scroll box, use the same front-end output-area no-scroll hook already used by the installed AiiDAlab home app and verify it in the browser; do not rely only on cell metadata.
