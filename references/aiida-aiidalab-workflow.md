# AiiDA and AiiDAlab Workflow

## Environment Checks

For real-instance testing, first collect:

- `sys.executable` and Python version from the same kernel/interpreter used by the app.
- Versions and import paths for `aiida`, `aiidalab`, `ipywidgets`, and the target packages.
- `pip check` before and after dependency changes.
- Current editable installs with `python -m pip show <package>`.

Stop before installing if dependency conflicts are already serious or directly relevant.

## Installs

Use the instance Python:

```bash
python -m pip install -e .
```

Use extras only when required by the tested feature. Prefer minimal dependency changes, and avoid loosening unrelated pins.

## AiiDA Provenance

- A WorkChain cannot take a WorkChain object as a normal input if the provenance connection must be a data node. Use stable data-node inputs, e.g. `RemoteData`, `Dict`, `StructureData`, `KpointsData`, and store external UUID strings only as metadata or `Str` inputs where appropriate.
- Do not rely on PKs outside the local session. Store UUIDs for user-facing persistence.
- Do not alter existing nodes. Submit new calculations/workflows.

## AiiDAlab Notebooks and Apps

- Keep submission and visualization responsibilities separate when workflows are heavy.
- Heavy scientific post-processing should run as an AiiDA CalcJob/WorkChain with a configured code, not in a viewer notebook.
- Viewer notebooks should load completed results and do light parsing/plotting only.
- Hide verbose logs in details/accordion areas, but keep warnings discoverable.
