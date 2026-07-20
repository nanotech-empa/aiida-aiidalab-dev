# Repository Ecosystem

## Typical Boundaries

- Workflow engines, CalcJobs, parsers, and provenance contracts typically live in plugin or workflow repositories such as `aiida-nanotech-empa`, `aiida-qe`, `aiida-cp2k`, or other domain packages.
- GUIs, notebooks, property plugins, and user-facing app flows typically live in AiiDAlab repositories such as `aiidalab-empa-surfaces`, `aiidalab-qe`, `aiidalab-qe-pp`, `aiidalab-openbis`, or similar apps.
- Shared widgets and UI building blocks may live in `aiidalab-widgets-base` or another common package.
- HPC setup, code registration, wrapper scripts, and site-specific configuration may live in setup/config repositories such as `aiidalab-empa-setup` and `aiidalab-alps-files`.

## Cross-Repository Checks

When modifying a workflow or plugin, check the connected GUI:

- Does the app import the moved/renamed class or entry point?
- Are all workflow inputs still exposed, validated, and given sensible defaults?
- Are output nodes, labels, extras, and provenance links still what the viewer/search notebook expects?
- Do dependency pins in the app still allow the workflow package version?

When modifying a GUI, check the connected workflow:

- Does the GUI submit real AiiDA WorkChains/CalcJobs for heavy work?
- Are GUI-only identifiers such as PKs converted to durable UUIDs or provenance inputs where needed?
- Does the workflow accept and store the metadata needed by search and viewer notebooks?
- Do viewer notebooks load completed outputs without rerunning heavy scientific work?

When modifying an AiiDAlab QE property plugin such as `aiidalab-qe-pp`:

- Verify the `aiidalab_qe.properties` entry point against the host `aiidalab-qe` extension API.
- Check settings models, submitted workflow inputs, result models, and viewers together.
- Confirm `pp.x`, PythonJob, and Critic2 code requirements in the actual target environment.
- Keep remote Python paths, code labels, computers, and environment setup out of reusable defaults.

When adding or changing an HPC code:

- Create distinguishable labels for experimental codes, e.g. `-skew`.
- Verify the code in AiiDA and smoke-test the wrapper on the target machine.
- Check whether `aiidalab-empa-setup` and `aiidalab-alps-files` need matching updates so future instances can configure the code reproducibly.

## Compatibility Targets

Before changing requirements, state the intended matrix:

- Python version range.
- `aiida-core` version range.
- AiiDAlab version range.
- ipywidgets major version.
- Relevant plugin/app versions.
- External code and post-processing versions, such as Quantum ESPRESSO, CP2K, Critic2, cp2k-spm-tools, or aiidalab-qe-pp.

Discuss requirement changes that raise minimum versions, drop old Python support, move to ipywidgets 8 only, or require a newer `aiida-core`. Keep compatibility changes minimal and local to the packages that need them.

## Mature Repository Style

For highly developed upstream repositories such as `aiida-core`, `aiida-cp2k`, `aiida-qe`, AiiDAlab core packages, and widely used shared widgets:

- Read local contribution patterns before editing.
- Prefer public APIs and established extension points.
- Add or update tests for behavior changes.
- Avoid monkey patches, local environment assumptions, and broad dependency loosening.
- Keep scientific behavior, provenance behavior, and UI behavior separate in commits when practical.
