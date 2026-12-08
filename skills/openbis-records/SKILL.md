---
name: openbis-records
description: Find and inspect openBIS samples, experiments, simulations, measurements and datasets, resolve ELN destinations and prepare record relationships. Use for record identity, inventory, linked datasets and microscopy readback.
---

# Work with openBIS records

For the meaning of an openBIS type, property, vocabulary or relationship, consult the installed AiiDAlab-openBIS app’s normative model in `docs/openBIS_schema_documentation.md`. In chat, read the relevant section with `openbis_guide(topic="schema")`, following `next_start` as needed. Use its documented codes, data types and link directions. Check the actual assignment on the connected instance with `openbis_schema(kind=…, type_code=…)` and inspect the record for its value or links. If the two definitions differ, report the documented definition and the observed difference. If a definition or value cannot be verified, say which evidence is missing. Never guess a property code from a display label or from an example in an old conversation.

Resolve a selected destination on the configured server. Keep the collection/experiment permID, project and space codes, and sample/material permID in separate fields. A sample display name can repeat across projects. For ambiguous matches, return the candidate identifiers and collections instead of selecting the first item. Cite the returned permID with its record link from the configured instance. For inventory counts, laboratory history, chemical structures or instrument details, use the [laboratory record guide](references/laboratory-records.md).

Read the actual object type, property assignments, parents/children and relevant dataset inventory. For pyBIS use the [identifier and bulk query procedure](references/pybis-lookups.md). For an inventory or gallery question, verify the relevant layer: a stored STM acquisition, its Imaging preview and a rendered Gallery card are distinct. Grouped spectra may produce fewer cards than acquired files.

For a proposed write, resolve the target experiment and the relationships allowed by the result type. For a simulation, a selected physical sample supplies context; its permID cannot select the destination experiment or by itself establish a parent relationship. Reuse unique shared provenance records and existing user-selected concepts. For a simulation export, query the server for the scientific result and its source UUID/role. Local AiiDA extras alone cannot establish that a record exists or that an earlier write failed. When the inventory is inaccessible, report why reconciliation is incomplete before another write.

**Pass to another skill:** instance identity without credentials, collection and object permIDs, the intended relationship, and the verified datasets or record URL. For import, distinguish a linked AiiDA archive from a data-only or preview dataset. For export, return the reviewed destination and any existing matches to the transfer procedure.
