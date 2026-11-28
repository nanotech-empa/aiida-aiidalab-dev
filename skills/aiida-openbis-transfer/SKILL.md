---
name: aiida-openbis-transfer
description: Coordinate AiiDAlab selection, AiiDA provenance and openBIS record handling for export of a stored calculation or import of a saved simulation. Use for requests such as “archive this result in my sample” even when no product names are mentioned.
---

# Transfer a stored scientific result

Use the installed app's native importer or shared exporter. Work from the identifiers returned by the relevant tools. The skills for app selection, AiiDA inspection and openBIS records supply complementary parts of the same task.

## Export from an app

1. Resolve the active app selection and its root UUID. For a whole ORCA entry the geometry/SCF workflow anchors the export. Use the shared exporter to discover associated analyses by stored provenance and geometry identity; preserve the narrower scope when the user selected an individual result.
2. Check the discovered roots, result roles, completeness and stored payloads. Carry the selected source profile and UUIDs into the preview. Each reviewed main process keeps its own single-root archive. Leave remote-only files as references.
3. Resolve the ELN instance, collection and selected material/sample by stable identifier. A verified selection permID disambiguates repeated names. With only a name, present the matching collection/permID pairs for a choice. Preview the proposed records, existing matches, parent relationships and missing datasets together with the source UUIDs. If the source selection, destination or discovered result set changes, regenerate the preview.
4. Use the host's available review/publish action. If only navigation is exposed, open the native form and report that publication is pending there. On publication, verify returned permIDs, relationships, archive inventory and source UUIDs on the server. After an interruption, reconcile partial records and retry only the missing components; an unreadable inventory is an unresolved result.

## Import from openBIS

Read the selected simulation's links and dataset inventory. Group selections sharing an archive so it is imported once. Check the main UUID against the selected record and open the native import route in the intended AiiDA profile. Following import, verify the process UUID, linked data and supported viewer there. A new local PK is expected across profiles. For a data-only simulation, offer the actual datasets for download; a preview image cannot restore workflow provenance. An absent viewer is a separate issue from archive import.

Conclude with the source UUID, destination record or receiving profile, and observed outcome (prepared, imported, published, reused, or incomplete).
