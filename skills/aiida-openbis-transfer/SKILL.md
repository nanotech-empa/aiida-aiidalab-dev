---
name: aiida-openbis-transfer
description: Coordinate AiiDAlab selection, AiiDA provenance and openBIS record handling for export of a stored calculation or import of a saved simulation. Use for requests to archive a calculation, including requests that mention a physical sample instead of an experiment.
---

# Transfer a stored scientific result

Use the installed app's native importer or shared exporter. Work from the identifiers returned by the relevant tools. The skills for app selection, AiiDA inspection and openBIS records supply complementary parts of the same task.

## Export from an app

1. Resolve the active app selection and its root UUID. For a whole ORCA entry the geometry/SCF workflow anchors the export. Use the shared exporter to discover associated analyses by stored provenance and geometry identity; preserve the narrower scope when the user selected an individual result.
2. Check the discovered roots, result roles, completeness and stored payloads. Carry the selected source profile and UUIDs into the preview. Each reviewed main process keeps its own single-root archive. Leave remote-only files as references.
3. Ask which openBIS experiment should contain the simulation. Resolve the active ELN, project and collection of type `EXPERIMENT`. Disambiguate matching names by project, identifier and permID. Open the native review even when the experiment is still to be chosen. A physical `SAMPLE` is optional context and its permID never selects the experiment.
4. Use the installed openBIS schema and exporter to classify each stored scientific result independently of its producing code (ORCA, CP2K or Quantum ESPRESSO). Follow the type's required and optional provenance. For example, an optimization links input model → geometry optimisation → final model. A minimum-energy path has both endpoint models as parents and at most its immediate preceding path. Never infer a sample, molecule or crystal parent from a chat selection. Refresh the review if the source, experiment or result set changes.
5. Use the host's available review/publish action. If only navigation is exposed, open the native form and report that publication is pending there. On publication, verify returned permIDs, relationships, archive inventory and source UUIDs on the server. After an interruption, reconcile partial records and retry only the missing components; an unreadable inventory is an unresolved result.

## Import from openBIS

Read the selected simulation's links and dataset inventory. Group selections sharing an archive so it is imported once. Check the main UUID against the selected record and open the native import route in the intended AiiDA profile. Following import, verify the process UUID, linked data and supported viewer there. A new local PK is expected across profiles. For a data-only simulation, offer the actual datasets for download; a preview image cannot restore workflow provenance. An absent viewer is a separate issue from archive import.

Conclude with the source UUID, destination record or receiving profile, and observed outcome (prepared, imported, published, reused, or incomplete).
