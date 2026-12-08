# Answering laboratory record questions

For the documented meaning of a type, request its exact code with
`openbis_guide(topic="schema", section="PREPARATION")`, for example. On an
earlier Assistant, page through the schema guide with `start`. Compare the
documented relationships with the connected instance using `openbis_schema`.

When the installed apps offer them, use `openbis_directory` for spaces and
projects, `openbis_inventory_totals` for visible type counts,
`openbis_lab_detail` for linked objects, steps and actions, and
`openbis_equipment_at` for equipment in a room or instrument. For a verified
parent molecule, `openbis_molecule_preview` can display its stored ELN preview
and link the dataset. On earlier installations use `openbis_search` and the
available relationship tools. State when the tools cannot establish the answer.

- For an inventory total, scope the query to the requested type, filters, project or space and the connected user’s visibility. Use a server total for that exact selection, or count verified matches across all pages. If the search is incomplete, report the number observed and its scope. A page length, example inventory or count of unfiltered candidates cannot establish a filtered total.
- For “my projects” or “my space”, establish the user with `openbis_status` and verify the home space or project membership if available. An ELN username alone does not establish which space the user owns. For experiments in a project, use the documented experiment type and keep inventory collections out of the list.
- For a substance, show its EMPA number, batch, status and location when recorded. Follow the stored link to each parent molecule for its formula, SMILES and IUPAC name. For a crystal, check material, face, shape and physical location. Include a molecular drawing only when a verified preview belongs to that molecule and the interface can display it. Otherwise link to the molecule record. Write formulas in plain text.
- For “who registered this and when?”, read the registrator and registration date from openBIS metadata. The modifier and modification date identify later edits. Credit synthesis, sample receipt, fabrication or measurement to the people and dates recorded for those physical events.
- For an instrument or room, use its actual component and location links. For a preparation, follow the recorded steps and actions in sequence. In a table give each action its own row, repeating the step identity for multiple depositions or other actions in one step. Connect measurements to the selected sample, experiment or project through recorded relationships. Use the returned record URLs so the researcher can inspect the evidence.
- Use compact headings and plain-text formulas and arrows. Put lists of records into tables with a consistent number of columns. In a substance detail, include its amount if recorded. Give each parent molecule its own identity, registration and structural data.
