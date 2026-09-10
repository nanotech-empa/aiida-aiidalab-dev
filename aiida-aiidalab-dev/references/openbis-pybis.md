# openBIS and pyBIS Application Work

## Schema Safety

- Inspect existing property types, object types, assignments, and instance counts before provisioning schema changes.
- Reuse compatible definitions. Never modify unrelated property types or `ELN_SETTINGS`/`GENERAL_ELN_SETTINGS` content as a side effect. If an existing definition is incompatible and has data, stop rather than replacing it silently; add a new type when that is the safe contract.
- Keep migrations auditable and narrowly scoped. Remove or change only identifiers explicitly approved by the maintainer.

## Identifiers and Queries

- Distinguish a collection/experiment permID from its project and space codes. A UI may return a collection permID, but an openBIS object `space` field normally needs the resolved space code. Resolve the collection first instead of passing its permID as a space identifier.
- Prefer direct permID lookup, direct property access, and server-side `where` filters. Avoid loading the full inventory and issuing one detail request per object or type; use bulk/DataFrame-style retrieval when profiling shows repeated calls dominate startup.
- Normalize relationship/property values at the pyBIS boundary because a linked value may arrive as an object, mapping, string, or sequence depending on API path and version.
- pyBIS can interpret ordinary attribute assignment on an openBIS entity as a server-property update. For a strictly client-only marker, use `object.__setattr__` narrowly and cover the behavior with a regression test.

## Export Identity and Shared Provenance

- Treat openBIS as the authoritative duplicate check. A local AiiDA extra may cache exported links, but it can disappear when a user imports or copies an AiiDA database.
- Define export identity at the scientific-result granularity needed by the schema. For split workflows, include a stable source UUID and a result role; reuse existing components and create only the missing components.
- Match shared `CODE`, `COMPUTER`, and `EXECUTABLE` objects before creating anything. Reuse a unique match; prompt the user to select or create when matching is missing or ambiguous. Never move an existing shared object between collections as part of export.
- Create relationships during object construction when the API supports it. Keep application-side markers separate from server properties.
- Treat multi-object exports as non-transactional unless rollback is implemented. Validate all required selections before the first write and make partial results identifiable for controlled cleanup.

## Import and Download

- Group selected simulation results by their unique archive/provenance object and import each archive once. Let AiiDA UUID deduplication restore the connected provenance graph.
- Importing an archive does not install missing AiiDA plugins, apps, viewers, codes, or credentials; report those as user-environment responsibilities.
- An unclassified simulation can still be importable when it links an AiiDA archive. A simulation without an archive is data-only and should expose its non-preview datasets for download instead.

## Safe Test Cleanup

- Before deleting test exports, inventory the exact graph read-only: objects, attached datasets, relationships, owners, collections, and references from outside the test scope.
- Use exact permIDs or UUIDs, preserve shared software/computer/executable/material records, and prefer recoverable soft deletion. Delete attached test datasets and test objects only after validating the target set.
- Query again afterward to confirm the intended records are inactive and preserved shared records remain active.

## Credentials and Diagnostics

- Never store session tokens, personal access tokens, or raw authenticated request payloads in source, tests, logs, PR comments, or living memory. Redact diagnostics and rotate any credential exposed in chat or output.
- Server-generated request JSON can reveal the failing identifier shape, but capture only the minimal redacted evidence needed to explain the fix.
