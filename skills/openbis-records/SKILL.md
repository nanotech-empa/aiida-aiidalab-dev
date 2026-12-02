---
name: openbis-records
description: Find and inspect openBIS samples, experiments, simulations, measurements and datasets, resolve ELN destinations and prepare record relationships. Use for record identity, inventory, linked datasets and microscopy readback.
---

# Work with openBIS records

Use the configured ELN connection and its visible schema. Resolve a selected destination on that server. Keep the collection/experiment permID, project and space codes, and sample/material permID in separate fields. A sample display name can repeat across projects. For ambiguous matches, return the candidate identifiers and collections instead of selecting the first item. Supply a record link only from the configured instance.

Read the actual object type, property assignments, parents/children and relevant dataset inventory. For pyBIS use the [identifier and bulk query procedure](references/pybis-lookups.md). For an inventory or gallery question, verify the relevant layer: a stored STM acquisition, its Imaging preview and a rendered Gallery card are distinct. Grouped spectra may produce fewer cards than acquired files.

For a proposed write, resolve the target experiment and the relationships allowed by the result type. For a simulation, a selected physical sample supplies context; its permID cannot select the destination experiment or by itself establish a parent relationship. Reuse unique shared provenance records and existing user-selected concepts. For a simulation export, query the server for the scientific result and its source UUID/role. Local AiiDA extras alone cannot establish that a record exists or that an earlier write failed. When the inventory is inaccessible, report why reconciliation is incomplete before another write.

**Pass to another skill:** instance identity without credentials, collection and object permIDs, the intended relationship, and the verified datasets or record URL. For import, distinguish a linked AiiDA archive from a data-only or preview dataset. For export, return the reviewed destination and any existing matches to the transfer procedure.
