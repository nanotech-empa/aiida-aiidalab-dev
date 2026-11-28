---
name: aiidalab-app-workflows
description: Choose and use an installed AiiDAlab app or viewer, resolve the current selection, and prepare changes to an app form using its own workflow guides. Use for Home navigation, scientific app setup and cross-app handoffs.
---

# Work with the installed AiiDAlab app

At Home, use the installed app inventory, declared workflow pages and the scientific objective to choose a destination. Inside an app, read its current form state, selected calculation or structure, and applicable app guide. Use the catalog returned by the host (including `read_workflow_guide` where available). An installed package, an old guide or a similarly named notebook alone does not establish an operable route.

Keep a new editable draft, a stored result and the current conversation selection distinct. Resolve “this” against the visible selection. If navigation is needed, pass the calculation UUID and use the app's own route for the requested workflow. Check the selection again when the form opens, especially after **Continue**, a reload, or a switch to another app. Do not bind a job solely by its display label.

Prepare changes through the app adapter, check current revision and validation, and show the proposed scientific inputs before a submission. On a read-only page, use the supported navigation or review form. Opening a result, preparing a draft and executing a confirmed action have different outcomes. For atomistic edits consult the [structure editor procedure](references/structure-editor.md).

**Pass to another skill:** app/page identity, selected structure or process UUID, draft revision if one exists, and which operations the current page actually exposes. For a calculation, combine this selection with AiiDA process inspection. For ORCA quantum energy use the installed ORCA workflow guide and the quantum workflow skill if available.
