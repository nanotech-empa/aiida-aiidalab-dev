---
name: aiida-process-results
description: Inspect the status, inputs, outputs and provenance of a calculation in an AiiDA profile. Use when someone asks what ran, why a result is missing, or which stored process and data should go to a viewer or ELN.
---

# Inspect an AiiDA calculation

Resolve the calculation in the active profile. Start with the selected process or an explicit UUID. A PK is useful for a local lookup; return the resolved UUID. If a search by label or formula finds several plausible jobs, show their process classes, times and identifiers so the user can identify the intended one.

Read the process class, state, exit status, call links and named outputs using the inspection tools available in this session. A parent WorkChain, its CalcJob and its result data have distinct identities. Follow the actual links from the selected root. A waiting parent may have a running child; a finished child alone does not establish success of the overall workflow. Interpret an exit code with its process class and report. For a failed workflow locate the relevant failed child and check what the parent did next, including retries.

For results, distinguish stored data in the AiiDA repository, an external remote/stash reference, and quantities derived for display. Preserve observable, units, spin channel and source output label where applicable. Report missing outputs and partial coverage explicitly. A read request does not require rerunning a calculation or fetching large remote files.

**Pass to another skill:** provide the active profile context, selected root UUID and process class, the producing process and result UUIDs/links where available, plus completeness and units. Pass plain values. Reload nodes by identifier at point of use in each thread. A viewer can open the selection; an exporter can check this evidence against its own discovery and preview.
