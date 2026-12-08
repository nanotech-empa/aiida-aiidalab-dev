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

Use the installed `openbis.laboratory` guide for Fábio’s answer conventions. For “last preparation”, rank recorded runs by registration when no physical run date is recorded. Check the experiment and step outputs. Link the run first, give a compact row per action and finish with the linked sample, measurement, instrument and imaging count. With older tools, follow each step to its output sample, then follow that sample’s measurement links. Put the record links in the answer itself.

- For an inventory total, scope the query to the requested type, filters, project or space and the connected user’s visibility. Use a server total for that exact selection, or count verified matches across all pages. If the search is incomplete, report the number observed and its scope. A page length, example inventory or count of unfiltered candidates cannot establish a filtered total.
- For “my projects”, get the current account with `openbis_status`. When available, `openbis_directory(kind="my_projects")` checks its session home or discovers the visible personal space matching the lab convention. Say how the scope was established. A project listing cannot establish recent activity. For “which experiments are there?”, retain the selected project identifier and look up collections of type `EXPERIMENT`. For an experiment summary use `openbis_experiment_overview` with the selected experiment's identifier, follow all member pages, and report its preparations, measurement targets and instruments, dataset counts and simulation records.
- For a follow-up on deposition settings, expand the selected preparation or deposition with `openbis_lab_detail`. Keep the action, substance, equipment slot and saved settings permID paired. Take run values and units from that saved record and its schema. A device's current defaults cannot establish what was used in an earlier preparation.
- For a substance, show its EMPA number, batch, status and location when recorded. Follow the stored link to each parent molecule for its formula, SMILES and IUPAC name. For a crystal, check material, face, shape and physical location. Include a molecular drawing only when a verified preview belongs to that molecule and the interface can display it. Otherwise link to the molecule record. Write formulas in plain text.
- For “who registered this and when?”, read the registrator and registration date from openBIS metadata. The modifier and modification date identify later edits. Credit synthesis, sample receipt, fabrication or measurement to the people and dates recorded for those physical events.
- For an instrument or room, use its actual component and location links. For a preparation, follow the recorded steps and actions in sequence. In a table give each action its own row, repeating the step identity for multiple depositions or other actions in one step. Connect measurements to the selected sample, experiment or project through recorded relationships. Use the returned record URLs so the researcher can inspect the evidence.
- Use compact headings and plain-text formulas and arrows. Put lists of records into tables with a consistent number of columns. In a substance detail, include its amount if recorded. Give each parent molecule its own identity, registration and structural data.
