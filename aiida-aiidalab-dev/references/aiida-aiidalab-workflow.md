# AiiDA and AiiDAlab Workflow

## Multiple Docker instances

When continuing work across the user's parallel instances, identify the current
runtime/profile and canonical component heads before interpreting a memory entry
as local state. Another instance's compatibility window or active preview does
not establish this instance's configuration. Read the latest shared memory and
compare installed skill files before synchronization: unpublished local additions
and newer remote records must both survive. Do not copy a live AiiDA config as a
source-transfer shortcut. Container/volume deletion or scientific-data migration
needs its own concrete plan and authorization.

For ORCA help, read the installed app-owned workflow guides and current tool
capabilities; the public index is `nanotech-empa/aiidalab-orca/docs/agents/README.md`.
Do not infer installed capabilities from an unmerged component's documentation.
Preserve versioned worker prefixes/Codes and active DMRG/QPU jobs. A source/docs change alone does
not justify restarting workers or replacing the shared research checkout.

## Manual GUI tests and browser tabs

Apply this to every app and include it in the browser operator's handoff:

1. Identify the tabs opened or reused for the named test; preserve unrelated
   tabs and other operators' drafts.
2. When the case is complete, record its outcome, result UUIDs and reopening
   route in the existing report or chat. This does not require creating another
   report or saving screenshots without authorization.
3. Close tabs belonging only to that completed case, including superseded app
   sessions and its temporary image/export views. Reuse the current session for
   the next case when appropriate instead of accumulating copies.
4. Keep only tabs still needed for active tests, unsaved drafts, job monitoring
   or pending user review; state the reason for any retained test tab.
5. Check the remaining tab list before continuing and report cleanup accurately.
   Browser housekeeping must not cancel jobs or shut down kernels/services.

Do not close tabs by app name or hostname alone: an unrelated calculation or
another chat may use the same instance. The operator who owns the test performs
the cleanup; a reviewer does not take over another active browser session.

## Composing a fix into a shared research preview

Check the canonical component and the installed assembly separately. A component
based on an older parent may lack working import routes, validation guards or
entry points already installed by another chat. Compose the focused delta onto
an installed-copy candidate, review that diff, and compare the full entry-point
map before replacing files. Record before/candidate hashes and keep a reversible
backup; do not copy an older whole file merely because its feature tests pass.

Determine how changed code is loaded before scheduling a daemon reload. A pure
helper read from package resources at submission and copied into the job can
take effect without reloading cached backend classes. A changed cached CalcJob
class may need a graceful restart. Coordinate a free point, preserve checkpoint
content and pause flags, and compare them afterward; do not play or kill processes
as part of activating a source patch. Existing authorization governs the exact
activation; explain any additional permission required by an explicit rule or
an actual tool rejection rather than inventing another approval gate.

Review the complete helper graph when qualifying GUI resource controls. Hidden
validators, automatic PDOS, catalog/export, cube and render stages need effective
budgets too. Check stored CalcJob options and thread environments, sequential
completion, stale-review invalidation and duplicate-submit prevention. A reused
result must disclose its original resources/storage policy and that no new job
runs; new requested settings do not describe an old calculation.

For checksum-gated native inputs, stage the file under an unchecked name. Make
the native program's expected filename available only after verification passes.
Test a verifier that never starts, as well as a digest mismatch: a serial shell
can continue after a failed helper launcher.

## Environment Checks

For real-instance testing, first collect:

- `sys.executable` and Python version from the same kernel/interpreter used by the app.
- Versions and import paths for `aiida`, `aiidalab`, `ipywidgets`, and the target packages.
- `pip check` before and after dependency changes.
- Current editable installs with `python -m pip show <package>`.
- Confirm that the environment satisfies Python >=3.12, `aiida-core` >=2.9.2 and AiiDAlab >=26.9.0, or identify the exact maintainer-approved compatibility exception, then record ipywidgets and the relevant app/plugin versions. These are the modern-line support targets chosen on 2026-09-26, not a claim that every existing instance or package declaration already meets them.

Treat an environment below those floors as outside the modern support target unless a maintainer has explicitly approved a compatibility window for the named branch or PR. Keep such an exception local to that work, test the required legacy/current boundary, record its retirement condition, and do not generalize it to other repositories. The preserved openBIS `v0.1.0` production snapshot targets Python 3.9/AiiDA 2.6 separately; it does not lower modern-line floors. Stop before installing if dependency conflicts are already serious or directly relevant.

## Alternate environments and persistent AiiDA state

A venv isolates Python packages, not AiiDA's persistent state. Unless explicitly
redirected, a newer interpreter uses the same home configuration as the running
instance. Loading that configuration, including through nominally read-only
`verdi` commands or pytest collection, can automatically upgrade its schema.
Existing kernels and daemons may keep working; startup hooks in the image can
then reject the rewritten file only when the container next starts. A successful
notebook or `verdi status` in the new environment is not restart validation.
This also applies to Conda, `uv run`, editable AiiDA checkouts and in-place core
changes, not just environments named `.venv`.

Before asking to create a genuinely necessary alternate environment, explain
its purpose and say plainly: “This environment may contain a newer AiiDA. If
it reads the live configuration, it can upgrade it and prevent the Docker
container from starting later, even while today's notebooks keep working.
I will give it separate AiiDA state and preserve the live configuration.”
Name the concrete isolation and recovery paths. Approval for the environment
does not authorize live configuration access, database migrations, shared
daemon control, or a production upgrade. Reuse prior approval only for the
same stated scope and isolation; do not ask repeatedly for that same action.

For an approved isolated environment:

1. Identify the actual server, kernel, daemon and startup interpreters/import
   paths; these may differ from the shell's `python`. Read the live config's
   `CONFIG_VERSION` as JSON without printing credentials, and inspect the
   alternate AiiDA source/metadata before executing it. Preserve the live config
   securely with its permissions and fingerprint. Use dated runtime evidence,
   not an image tag alone, to determine supported schema versions.
2. Before the first import, CLI call, install hook, test or collection command,
   set `AIIDA_PATH` to one fresh, task-specific directory outside the live home
   config and app-discovery roots. Supply it explicitly to every subprocess and
   kernel; activation of a venv alone is insufficient. Do not use an empty
   value, a search path containing the live directory, or a symlink to it.
   Do not persist this override in shared shell startup files.
3. Verify the resolved configuration directory using the alternate interpreter
   with the override already set. Do not assume environment-variable spelling
   proves isolation: AiiDA can append `.aiida` to the supplied path. For example,
   after assigning a fresh `task_aiida_root`, run:

   ```bash
   AIIDA_PATH="$task_aiida_root" "$task_python" -c \
     'from aiida.manage.configuration.settings import AiiDAConfigDir; print(AiiDAConfigDir.get().resolve())'
   ```

   Only proceed when that resolved path is distinct from the live config.
4. Use fresh disposable test profiles with independent database/repository and
   broker/daemon state. Never clone the live config wholesale: different config
   files can still reference the same database or repository. Real-instance
   integration uses the existing runtime; accessing production with a different
   core version requires a separately explained and authorized migration plan.
5. Compare the live config fingerprint and schema after the work. If it changed
   unexpectedly, stop alternate-environment execution, preserve both versions,
   inspect the diff securely, and report the change before further testing.
   Confirm that the startup runtime can read the config. An actual restart needs
   an authorized maintenance window after checking running work; never stop a
   live instance merely to validate documentation. Report restart safety as
   unverified if only current-process health was checked.

### Recovery from a configuration-version startup failure

Read container logs and compare the persistent config schema with the startup
runtime before changing packages or resetting a profile. Preserve the failing
file and use a newer AiiDA's supported `verdi config downgrade <version>` when
appropriate. A pre-upgrade backup can be restored when comparison confirms it
preserves all current profile/settings changes and is compatible with the
startup runtime. Do not merely lower version markers for an unknown migration,
overwrite newer settings with a stale backup, reset the instance, delete a
volume, or migrate the scientific database to fix a config-only mismatch.

After an authorized repair/restart, verify server/container health, the actual
runtime's `verdi status`, storage/broker access and daemon health. Record the
commands and results without credentials or local PKs. Configuration recovery
does not downgrade a database schema; diagnose any storage incompatibility
separately. See the dated October 5 incident in
`../memory/topics/aiida-aiidalab-platform.md` and the maintained
[AiiDA configuration-schema guidance](https://aiida.readthedocs.io/projects/aiida-core/en/stable/reference/configuration_schema.html).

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

### Selective recovery of a missing parent task

An unfinished database process is not automatically a repair target. Inventory
explicit `created`/`running`/`waiting` states, pause flags, caller/child UUIDs,
checkpoint availability and the actual remote job first. Intentionally paused,
superseded parents and their children must remain paused. The read-only
`scripts/aiida_node_summary.py --unfinished` helper exposes this inventory.
Do not combine `verdi process list --all` with state flags expecting the latter
to narrow the output; use explicit QueryBuilder filters when needed.

For an authorized recovery of one known workflow:

1. Check the installed AiiDA version, daemon and broker health. Distinguish a
   finished child awaiting parent handling from an active/queued CalcJob, a
   deliberate pause, exhausted budget, or a genuinely missing daemon task.
2. A read-only process-controller `get_status(pk)` RPC can establish whether
   the parent is reachable. Resolve nested futures with
   `plumpy.futures.unwrap_kiwi_future(...).result(timeout=...)`. `NO_ROUTE`
   alone is insufficient: a task might still be queued. Check the queue and
   recent daemon reports before creating another task. Passive AMQP queue
   inspection can read ready-task counts without enabling a management plugin;
   ready counts do not include tasks already held by workers.
3. Preserve a local snapshot of the parent's checkpoint, input UUIDs and the
   relevant pause states; keep secrets out of logs/publication. Recheck the
   parent immediately before mutation. Select one existing parent UUID and
   confirm there is no new active child or duplicate scheduler job.
4. In the inspected AiiDA 2.8 installation, the same operation used by
   `verdi process repair` can be targeted through the existing manager's
   process controller: `continue_process(pk, nowait=False, no_reply=True)`.
   This reloads the saved process rather than submitting a new parent or
   editing its stored state. `nowait=False` keeps the broker task pending
   until the process ends; `no_reply=True` avoids waiting in the CLI for the
   whole scientific workflow. Inspect the installed implementation before
   applying this version-specific mechanism elsewhere. Send it once, then
   inspect the parent and its reports before considering any retry.
5. Verify that the same parent UUID becomes reachable, consumes the finished
   child exactly once, and produces only the intended next batch. Compare
   input UUIDs, latest restart-folder identity, execution settings and protected
   runtime files. Confirm scheduler acceptance separately from CalcJob creation.

`verdi process repair` remains the standard whole-profile database/queue repair
when that scope is intended. In the inspected version it requires a stopped
daemon; it also contains database-connection cleanup. Inspect its current
implementation and dry-run behavior before using it on a shared instance.
When unrelated work must remain undisturbed, prefer a verified single-parent
recovery to whole-profile repair. A correctly reconciled existing task should be skipped;
running repair does not inherently imply a duplicate scientific parent.

A finished local workflow with retrieved results needs no revival. When only
intentionally paused predecessors remain, report that finding and leave them
alone. A missing task after restart does not prove a RabbitMQ consumer or
acknowledgment timeout; distinguish the observed failure from its unproven cause.

### Reachable but paused transport monitoring

After an SSH interruption, compare the database status with a live controller
`get_status(pk)` response and the actual scheduler/native output. In the
November 10 CP2K case the stored pause flag was false while the reachable
worker reported paused; the remote job had already finished. A stale stored
`QUEUED` state did not describe its current Slurm state.

When the existing process is reachable and reports paused, renew/verify normal
CSCS authentication first, preserve its checkpoint/input identities, and use
the supported play/unpause operation on that exact process. In the inspected
AiiDA 2.9.2 runtime this was `controller.play_process(pk)`, with its nested
future resolved as above. Do not enqueue `continue_process` or resubmit the
scientific job merely because its database status looks stale. Verify retrieval,
per-state parsing and advancement of the same parent, preserving the original
input UUIDs and remote job identity. A genuinely unreachable/missing task still
needs the distinct recovery audit above. Old authentication errors alone do
not establish a current block after a successful normal SSH check.

### Recovery in history and result viewers

An original paused parent and a successful standalone continuation are different
provenance nodes. Keep their actual states intact. Follow an explicit source
UUID or a validated result identity in the application view; show **Continuing**
while the intended continuation is active and **Recovered / Open results** only
after successful completion with a real spectrum. Suppress an extra Continue
action while a linked continuation is active. Test the completed adaptive
workflow type as well as legacy recovery wrappers. Execution-only thread-policy
changes may be excluded from result matching, but ground-state identity,
Hamiltonian, cutoff, bond cap and spectral grid must still match. Never fix the
display by rewriting stored process labels, outputs, inputs or terminal states.

## Restart and Pause Policy

Preserve the workflow's supported automatic walltime/restart behavior. A native
walltime stop with a usable WFN is not by itself an exhausted-retry failure;
inspect the actual parent restart handler, attempt limit and saved checkpoint
before requiring manual intervention. Do not reduce existing automatic retries
while adding UI limits or defensive guards.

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

## CP2K automatic WFN discovery and imported provenance

When no WFN path is supplied, attempt the app's automatic compatible-WFN search
unless the user explicitly selected Skip. An imported source Computer may lack
local AuthInfo even though the selected submission Computer is configured and
reachable. Access a candidate through the selected destination's verified
identity/account; matching hostnames alone do not establish access equivalence.
Preserve original Computer/RemoteData nodes and provenance.

An inaccessible or missing optional candidate should be diagnosed and skipped;
if none is usable, let the workflow build its normal fresh initial SCF. Do not
swallow a real destination transport/configuration error or weaken an explicitly
required restart path. Test both discovery and actual child-builder branches
with imported provenance and a copy of parent options. A registered Code or
successful raw SSH probe alone does not prove the AiiDA submission route.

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

Assess packaging collisions by supported-runtime impact. Generic top-level
dependency `tests/` files can collide without affecting an application's runtime
imports. Record exact affected files and recovery bytes, and apply the same
criterion to all owners. Do not invent an ownership-precedence rule or require
a private prefix, downgrade, upstream release wait or extra deployment mechanism
solely to protect unused dependency tests. Actual runtime/source collisions need
their own diagnosis. The November 2026 pyBIS 7 wheel case used normal pip with an
exact small overlap backup; its packaging issue was disclosed separately.

Distinguish executable installation, runtime verification, AiiDA Code/Computer
registration and a real GUI-submitted execution. A catalog entry or existing Code
does not install its scientific binary. Keep reusable installers in maintained
setup/catalog sources, not private session memory. Native runtime metadata must
match the public app selector's actual contract; do not duplicate a qualified
runtime merely because its Code extras were registered in the wrong shape.

For reviewed service control, retain an action/phase receipt even if a later
postcondition fails. Query supported current status and bounded readiness before
repeating a control: a stale daemon PID file after stop, or a consumer count of
zero during worker startup, does not by itself mean that the control failed.
Preserve the failed observation and reconcile the actual state. Consistent
online disk-objectstore preservation uses its public backup protocol, rather
than a plain tar of a live SQLite pack index and packs.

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
- Fix the canonical Git-tracked notebook entry points and imported app modules, and validate the behavior they deliver. AiiDAlab/Jupyter numbered copies such as `search-0.ipynb`, `submit-1.ipynb`, and `view-2.ipynb` are runtime artifacts, not additional development targets. Leave them out of source edits, synchronization, commits, and PRs. Inspect one only when needed to diagnose a live session or when the user asks to recover unique source; compare against the canonical notebook before promoting any source change.
- For a cross-app GUI integration, launch the canonical host app and use its actual navigation. A scratch notebook that constructs the result widget does not validate the host's imports, configuration paths or cached classes. Use an owned test session, preserve existing user kernels, and distinguish stale in-memory code from a different branch before diagnosing synchronization problems.
- Treat every top-level directory under an AiiDAlab app-discovery root such as `/home/jovyan/apps` as a potential app. Never create logs, caches, temporary downloads, or helper directories there. Anchor runtime paths to the real app root derived from `Path(__file__).resolve()`, not the notebook server's current working directory, and give subprocesses an explicit app-root `cwd` when they use relative resources.
- Pytest imports test modules during collection, so every top-level `mkdir`, `open`, logger initialization, subprocess launch, and external call is a real side effect even if collection later fails. Keep test-module imports side-effect free; use fixtures such as `tmp_path`, and never construct a runtime path from `Path.cwd().parent`.
- In a real checkout below an AiiDAlab discovery root, run `scripts/audit_aiidalab_apps_root.py` immediately before and after pytest, including `--collect-only`. A successful focused test is insufficient if collection polluted the shared app root. Add a repository-local session/collection/finish guard when tests have previously polluted that root.
- Multiple Codex chats and notebook kernels share the same filesystem. Before changing a dirty checkout, inspect recent session activity and live processes. If an unexpected top-level app directory appears, first record `stat`, contents, open users, and process working directories; correlate its creation time with tool calls in the session logs. Remove or move only the exact confirmed artifact after preserving evidence.
- Some AiiDAlab Docker environments forbid the user namespaces required by the workspace patch helper and report `bwrap: No permissions to create a new namespace`. Once this exact environment limitation is confirmed, do not repeatedly retry the same helper. Use a narrowly scoped, assertion-guarded replacement through an available write mechanism, then inspect the diff and run `git diff --check`, compilation, and focused tests.
- When one widget code path must support ipywidgets 7 and 8, normalize version-dependent values at the boundary. In particular, `FileUpload.value` can be a mapping in ipywidgets 7 and a tuple/list of file records in ipywidgets 8. Keep the core logic version-neutral and comment the reason for the compatibility branch.
- Give placeholder dropdown entries an explicit sentinel value and explicitly initialize the dropdown to it. Before any external write, reject `None`, the empty string, and the sentinel so a missing experiment or collection cannot create a partial graph.
- Keep all canonical AiiDAlab entry points in normal page flow: submission, model editors, search/history, restart, and results, including plots, expanded input tables, and diagnostics. Use a shared front-end output-area no-scroll hook (as in the installed AiiDAlab home app) and remove explicit output/table height limits that create nested scrolling. Set canonical cell metadata consistently, but do not rely on it alone: output updates can trigger automatic scrolling. Verify the affected canonical notebook in the browser with realistic tall output and after view changes. Scrolling inside actual input controls, such as text editors and multi-select site lists, remains appropriate.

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


## Common structure-editor tools in the embedded assistant

Keep reusable geometry-chat tools in `nanotech-empa/aiidalab-ai-assistant` and bind
them explicitly to the host's current ASE draft and native widget callback.
Surfaces/Nanoribbons use `StructureTools`; ORCA and PythTB have app-owned bindings.
Provide bounded one-based atom/neighbor inspection, revision-checked previews,
application and undo. Pending edits retain serialized ASE data only. Preserve
cell/PBC, constraints, source provenance and manual edits; never mutate stored
scientific nodes or implicitly run a solver. Test actual host widget updates and
review invalidation as well as tool-level geometry. All providers receive the
same guide/tool contract.

Retain native group distances/angles unless a scientific change was explicitly
agreed. A rigid orientation correction can align CH2's H-H direction with a local
sheet normal (global Z only for a sheet in XY). Verify covariance on tilted
structures, exact internal-distance preservation and contacts. Keep an explicit
reference/torsion and a raw-native orientation option. The UI's rounded axis
strings must not silently replace precise tool arguments. Distinguish an added
=CH2 group from adding one H to an existing CH termination; clarify consequential
valence/hybridization/charge/spin choices. Guides cannot replace missing bindings.

For an existing StructureData selected from chat, call the application's
native database load action. Retain the original node identity through review
and submission when the geometry stays unchanged. Copying only ASE geometry
can strip the creator and break automatic WFN lookup despite identical atoms,
cell and tags. Inspect saved creator links and destination access separately.

For cross-app chat, the requested operation selects the destination notebook.
The conversation carries the verified source result and stays available to
resume with **Continue**. Verify the actual tool registry and link target
for each declared app workflow. When import is requested, pass the exact
openBIS simulation permID to **Import simulations**. The import GUI handles
the archive and builds the result viewer URL with the receiving profile's
local PK.
