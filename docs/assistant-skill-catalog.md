# Skill catalog for the AiiDAlab assistant

`catalog.json` is the installable inventory for the embedded assistant. Its five EMPA packages contain operating guidance; the five Qiskit entries point to complete packages in the upstream repository. Developer procedures, private living memory and support history have separate audiences and are outside this inventory. Package installation and per-request skill selection are independent.

## Discover and install

Each entry has a stable `id`, display title, searchable families, package directory and source. Resolve the chosen catalog branch/tag to a full Git commit once per check. For the EMPA source, `catalog-commit` denotes that same commit; external entries specify an immutable upstream commit. Compare the complete package directory's Git tree ID across revisions, including nested references. A change to another package or to this README alone should not propose reinstalling every skill. Record the source repository, resolved commit, path and directory tree ID after installation. An external update enters the catalog by reviewing a new upstream pin.

`recommend_when` is an OR of capability sets; all capabilities in a set must be present in the installed instance. Treat `requires_skills` as transitive prerequisites of a selected package. Offer missing prerequisites together; a dependency does not have to match an independent recommendation. Family filters use membership and do not restrict dependency resolution. `optional_skills` lists companions to offer individually for a relevant question. Skills such as SQD can be useful for advice even without hardware. Capability keys are a contract for the assistant integration and can be advertised by a versioned app manifest or mapped from a verified existing guide, tool or native page.

| Capability | Evidence to map in the host |
| --- | --- |
| `aiidalab.apps`, `aiida.inspect` | Installed app inventory/navigation; profile-backed process inspection |
| `openbis.records` | Configured integration for record lookup or a native records page |
| `openbis.import-aiida`, `openbis.export-aiida` | Native archive import or stored-result export route, respectively |
| `quantum.app-energy` | Installed app guide/page for a quantum-energy workflow, e.g. ORCA's quantum-energy guide |
| `quantum.fermions`, `quantum.sqd` | A declared fermionic workflow or sampled-subspace solver |
| `quantum.mitigation`, `quantum.runtime-code`, `quantum.managed-workflows` | Specific mitigation, Runtime programming or IBM Managed Workflows capability or user interest |

On first launch and **Check skills update**, scan installed apps, guides and available routes across sections. List newly applicable packages and updates separately; show source and current/proposed revision. Include updates to already-installed packages even when they no longer match recommendations. Keep user choice; a removed app does not imply deleting its skills. If fetching or authentication fails, keep working from the installed set and distinguish “could not check” from “up to date.” Fetch only the selected packages and dependencies, preserve upstream notices and licenses, verify the expected tree and stage replacements before switching the installed set. Local modifications need a visible conflict decision. Keep source credentials outside chat and model context.

## Use skills together across providers

Extend the existing provider-independent guide discovery in the assistant. Show each installed skill's ID and frontmatter description to the model; make its instructions and package-local references readable on demand. Allow lookup of an optional catalog ID and offer installation if the skill is missing. Include current app, selection and actual tool schemas, allow multiple skills per turn, and record which revisions supplied guidance. The host resolves resources within installed packages and executes its registered tools. Installation alone grants no new actions. The active page may offer only navigation to a native form.

Routine process inspection uses one skill. For “Archive this result in my selected sample,” start from the selected calculation, resolve its UUID and stored outputs, ask which experiment should contain it and show the native export preview. Preserve the experiment identity separately from any optional material context. Follow the scientific result type for provenance. Carry these identifiers across Home, scientific app and ELN pages. Recheck the selection when a draft or destination changes. For “compare the sampled ORCA energy to the classical reference,” use the app bridge and AiiDA evidence, then load the relevant upstream fermion/solver skill for the user's particular decision. Avoid loading every Qiskit package for a simulator-only result lookup.

## GUI acceptance examples

- On a fresh Home, show only recommendations matching the installed capabilities. After adding an ELN transfer integration, recheck and offer the transfer skill plus missing prerequisites. Check again after installation to verify idempotence.
- Change a single package in the selected catalog or an upstream pin. Show updates for packages whose contents changed. An unrelated edit to the catalog repository should yield no package update.
- From a selected ORCA result, request an export without naming any skill. Verify the original UUID, reviewed ELN destination and actual route in the native form. With only a navigation tool, report that publication is pending. A verified selected permID resolves even when names repeat. With only a name and two matches, request a choice. After switching the result, refresh the preview.
- In a quantum-energy section, use the relevant installed upstream skill without changing its files. Record the source and separate simulator, hardware and downstream classical results. Exercise at least two tool-capable providers through the same discovery path.
