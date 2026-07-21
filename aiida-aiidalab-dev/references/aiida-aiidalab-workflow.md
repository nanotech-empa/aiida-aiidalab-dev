# AiiDA and AiiDAlab Workflow

## Environment Checks

For real-instance testing, first collect:

- `sys.executable` and Python version from the same kernel/interpreter used by the app.
- Versions and import paths for `aiida`, `aiidalab`, `ipywidgets`, and the target packages.
- `pip check` before and after dependency changes.
- Current editable installs with `python -m pip show <package>`.
- Confirm that the environment satisfies the mandatory Python >=3.12 and `aiida-core` >=2.8 floors, then record AiiDAlab, ipywidgets, and the relevant app/plugin versions.

Treat an environment below Python 3.12 or `aiida-core` 2.8 as unsupported; report it instead of adapting the code or tests to preserve old-version compatibility. Stop before installing if dependency conflicts are already serious or directly relevant.

## Installs

Use the instance Python:

```bash
python -m pip install -e .
```

Use extras only when required by the tested feature. Prefer minimal dependency changes, and avoid loosening unrelated pins.

Do not add test environments or constraints for Python <3.12 or `aiida-core` <2.8. Discuss other requirement changes before implementing them when they raise AiiDAlab, ipywidgets, or plugin/app minimums, and identify the connected repositories that must be checked.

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
