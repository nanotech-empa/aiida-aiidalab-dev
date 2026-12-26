# Skill catalog for the AiiDAlab assistant

`catalog.json` is the installable inventory for the embedded assistant. The EMPA packages contain operating guidance. The Qiskit entries point to complete packages in the upstream repository. Developer procedures, private living memory and support history have separate audiences and are outside this inventory. Package installation and per-request skill selection are independent.

## Discover and install

Each entry has a stable `id`, display title, searchable families, package directory and source. Resolve the chosen catalog branch/tag to a full Git commit once per check. For the EMPA source, `catalog-commit` denotes that same commit; external entries specify an immutable upstream commit. Compare the complete package directory's Git tree ID across revisions, including nested references. A change to another package or to this README alone should not propose reinstalling every skill. Record the source repository, resolved commit, path and directory tree ID after installation. An external update enters the catalog by reviewing a new upstream pin.

`recommend_when` is an OR of capability sets; all capabilities in a set must be present in the installed instance. Treat `requires_skills` as transitive prerequisites of a selected package. Offer missing prerequisites together; a dependency does not have to match an independent recommendation. Family filters use membership and do not restrict dependency resolution. `optional_skills` lists companions to offer individually for a relevant question. Skills such as SQD can be useful for advice even without hardware. Capability keys are a contract for the assistant integration and can be advertised by a versioned app manifest or mapped from a verified existing guide, tool or native page.

| Capability | Evidence to map in the host |
| --- | --- |
| `notebooks.edit` | Workspace discovery and registered notebook read/create/edit file tools; no kernel execution |
| `aiidalab.apps`, `aiida.inspect` | Installed app inventory/navigation; profile-backed process inspection |
| `openbis.records` | Configured integration for record lookup or a native records page |
| `openbis.import-aiida`, `openbis.export-aiida` | Native archive import or stored-result export route, respectively |
| `siesta.workbench`, `siesta.analysis`, `siesta.neb` | SIESTA app manifest advertising calculation setup, electronic continuations and native NEB respectively |
| `quantum.app-energy` | Installed app guide/page for a quantum-energy workflow, e.g. ORCA's quantum-energy guide |
| `quantum.fermions`, `quantum.sqd` | A declared fermionic workflow or sampled-subspace solver |
| `quantum.mitigation`, `quantum.runtime-code`, `quantum.managed-workflows` | Specific mitigation, Runtime programming or IBM Managed Workflows capability or user interest |

On first launch and **Check skills update**, scan installed apps, guides and available routes across sections. List newly applicable packages and updates separately; show source and current/proposed revision. Include updates to already-installed packages even when they no longer match recommendations. Keep user choice; a removed app does not imply deleting its skills. If fetching or authentication fails, keep working from the installed set and distinguish “could not check” from “up to date.” Fetch only the selected packages and dependencies, preserve upstream notices and licenses, verify the expected tree and stage replacements before switching the installed set. Local modifications need a visible conflict decision. Keep source credentials outside chat and model context.

## Use skills together across providers

In assistant 0.3.0, open **Skills** in Home or any integrated panel. **For this turn** accepts multiple installed skills; the assistant can read additional package-local guidance on demand. **Apply selected skills** installs the selected packages and dependencies. The installed list identifies each package by repository, commit, path and Git tree. Packages and references are shared across panels for that user. The host executes the registered page tools. The default user skill store is `user-skills/` under the assistant state directory, separate from Codex skills and private development memory. See the [released assistant instructions](https://github.com/nanotech-empa/aiidalab-ai-assistant/blob/v0.3.0/README.md#user-skills) for trusted local mirrors and the catalog ref.

For “Archive this result in my selected sample,” resolve the stored process UUID and outputs. The native export review may open before an experiment is chosen. Resolve the destination EXPERIMENT by identifier/permID within the target ELN. Keep the physical SAMPLE as separate context and derive scientific relationships from stored provenance. Recheck UUID, ELN, destination experiment and review revision after navigation. For a comparison with a classical ORCA reference, load the app quantum guidance and the specific upstream skill relevant to the scientific decision.

## GUI acceptance examples

- On a fresh Home, show only recommendations matching the installed capabilities. After adding an ELN transfer integration, recheck and offer the transfer skill plus missing prerequisites. Check again after installation to verify idempotence.
- Change a single package in the selected catalog or an upstream pin. Show updates for packages whose contents changed. An unrelated edit to the catalog repository should yield no package update.
- From a selected ORCA result, request export without naming a skill. Verify the calculation UUID, ELN and reviewed destination experiment, including two same-name experiments in different projects. With just a sample selected, open the review and request an experiment. Opening review alone must report publication pending. A change of result or destination invalidates the old review.
- In a quantum-energy section, use the relevant installed upstream skill without changing its files. Record the source and separate simulator, hardware and downstream classical results. Exercise at least two tool-capable providers through the same discovery path.
