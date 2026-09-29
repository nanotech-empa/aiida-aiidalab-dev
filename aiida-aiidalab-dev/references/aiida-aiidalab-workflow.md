# AiiDA and AiiDAlab Workflow

## Environment Checks

For real-instance testing, first collect:

- `sys.executable` and Python version from the same kernel/interpreter used by the app.
- Versions and import paths for `aiida`, `aiidalab`, `ipywidgets`, and the target packages.
- `pip check` before and after dependency changes.
- Current editable installs with `python -m pip show <package>`.
- Confirm that the environment satisfies Python >=3.12, `aiida-core` >=2.9.2 and AiiDAlab >=26.9.0, or identify the exact maintainer-approved compatibility exception, then record ipywidgets and the relevant app/plugin versions. These are the modern-line support targets chosen on 2026-09-26, not a claim that every existing instance or package declaration already meets them.

Treat an environment below those floors as outside the modern support target unless a maintainer has explicitly approved a compatibility window for the named branch or PR. Keep such an exception local to that work, test the required legacy/current boundary, record its retirement condition, and do not generalize it to other repositories. The preserved openBIS `v0.1.0` production snapshot targets Python 3.9/AiiDA 2.6 separately; it does not lower modern-line floors. Stop before installing if dependency conflicts are already serious or directly relevant.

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

Do not add test environments or constraints below the modern support floors unless the named branch or PR has an explicit compatibility requirement. In that case, test only the required legacy/current boundary and record when the exception can be removed. Discuss other requirement changes before implementing them when they raise AiiDAlab, ipywidgets, or plugin/app minimums, and identify the connected repositories that must be checked.

An app reinstall repairs an app; it is not implicit authorization to upgrade or
downgrade the shared platform. Review direct and transitive dependencies and
post-install hooks. Probe installers with intercepted calls before risking the
live environment, and check cache/state refresh after partial failure.
Installer constraint enforcement discussed in
[aiidalab/aiidalab#537](https://github.com/aiidalab/aiidalab/pull/537)
is a design proposal, not an already implemented platform guarantee.

## Widget and background-task lifetime

Separate three questions: can the kernel exit, can discarded widgets be
collected, and does repeated use keep resident memory bounded? Daemon threads
address the first, not automatically the other two. Removing a widget from
`children` does not dispose its observers, links, timers, or owned children.
Make cleanup idempotent, cancel replaceable callbacks on close, unlink owned
links, and preserve shared layouts/models owned elsewhere. Prefer an owned
event-loop callback for transient UI messages; do not start headless timer
threads when no UI loop exists. Validate repeated create/replace/close cycles
and distinguish reference-release tests from browser/RSS soak tests.

Durable upload/write workers are different: do not make them disposable on
viewer close. Use explicit supervision, bounded logs and lifecycle ownership.
`redirect_stdout` is process-global even when its destination discards output;
it is not a thread-local logging solution.

Measure notebook-server and kernel RSS separately. A disconnected kernel's
widget traffic can accumulate in an unbounded server-side offline buffer while
also refreshing the idle timer. Check connection counts, IOPub rates, buffer
policy and culling semantics; an idle timeout is not a maximum lifetime.
For a buffering change, test reconnect/output-loss behavior explicitly. Do not
shut down disconnected kernels without authorization: their in-memory state
may still matter. See the dated measurements and current Docker-stack issue in
`../memory/topics/aiida-aiidalab-platform.md`.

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

### End-to-end property-plugin submission validation

A standalone property WorkChain finishing successfully proves the backend path,
not the complete AiiDAlab app path. For a real app-submission check:

1. Verify that the installed distribution exposes the expected host extension
   entry point and that loading it returns the configuration, resource,
   workchain and result components expected by the host app.
2. Check the live profile, daemon, broker, selected codes and required data
   groups. Run `pip check` after any dependency repair.
3. Exercise the property adapter through the host parent builder, for example
   `QeAppWorkChain.get_builder_from_protocol()`, and validate the resulting
   parent inputs. Do not stop at the property's own `get_builder_from_protocol()`.
4. Submit the host parent and record durable UUIDs for the parent and property
   child. The real AiiDAlab submission model stores serialized `ui_parameters`,
   the selected `workchain` data and the structure formula as extras. A manual
   integration probe must mirror those extras on its newly submitted parent if
   the result must appear in app history; never retrofit unrelated existing
   provenance.
5. Confirm the parent, property child and relevant calculation children finish
   successfully, then instantiate the property's result model with the parent
   UUID and verify it resolves the child outputs and produces its plot/table
   data.

For molecular QE properties, also inspect UI one-based versus workflow
zero-based atom indices, `gamma_only`, the 1x1x1 k-point choice,
`assume_isolated`, code resources and the pseudopotential family. Report
scientific output as a smoke-test result with its exact inputs, not as a
reference value.
