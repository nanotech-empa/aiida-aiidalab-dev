# openBIS and pyBIS Application Work

## Schema Safety

- Inspect existing property types, object types, assignments, and instance counts before provisioning schema changes.
- Reuse compatible definitions. Never modify unrelated property types or `ELN_SETTINGS`/`GENERAL_ELN_SETTINGS` content as a side effect. If an existing definition is incompatible and has data, stop rather than replacing it silently; add a new type when that is the safe contract.
- Keep migrations auditable and narrowly scoped. Remove or change only identifiers explicitly approved by the maintainer.

For `aiidalab-openbis`, the authoritative object model is
`docs/openBIS_schema_documentation.md`, with `docs/simulation_object_types.md`
as its companion guide. New simulation classes or object/property definitions
must update these documents together with the Python/LinkML definitions,
provisioner and affected agent guidance. Reusing existing types does not require
inventing a new schema or running a server migration.

## ELN Settings and Inventory navigation

- Before editing `ELN_SETTINGS` on `GENERAL_ELN_SETTINGS`, capture the stored
  JSON and the effective `inventorySpaces` and `inventorySpacesReadOnly` on the
  target instance. When the property is unset or a list is absent, resolve the
  defaults with the installed ELN profile and the spaces visible to that
  account. A missing list can inherit defaults. An explicit empty list hides
  the corresponding navigation sections without deleting inventory data.
- For the first persisted edit, start from the effective settings and carry
  both inventory lists forward. For later edits, retain unrelated settings,
  including both lists and all other object-type flags. Before writing a
  `SHOW` or `SHOW_ON_NAV` change, review the diff against the effective settings
  and save the prior state for recovery.
- After a visibility change, read back both lists and verify Inventory, Stock,
  and the intended object view in a fresh ELN session. For a first persisted
  edit, exercise **Settings → Edit → Save** on an isolated demo and recheck the
  lists and navigation. A readback of the changed flag alone misses settings
  the form may serialize as empty on its next save.

## Shared app export entry points

- Across chat, native review and publication, carry the selected source UUID, ELN instance, destination EXPERIMENT permID and form revision. A physical SAMPLE can be retained as context; it does not supply the experiment or create a scientific parent. If the experiment is still unknown the review can open with no destination. Check the result type and stored provenance before proposing relationships.

- Reuse the common exporter for experiment, molecule/material selection,
  preview, provenance mapping, duplicate checks and retry. For a whole-entry
  action such as ORCA's, the app supplies the geometry/SCF workflow UUID; scope
  discovery and scientific category assignment belong in the shared backend.
  Do not add a second app-specific picker that exports one analysis at a time.
- Independent downstream workflows can belong to the same app entry. Follow
  stored provenance and exact geometry identity, including sibling analyses;
  matching formulas or labels alone are insufficient. Preview, executable
  preflight, publication and recovery must agree on that scope. Require a fresh
  review if the result set changes before publication.
- Export what the app has already stored in AiiDA. Remote/stash provenance is
  an external reference, not an instruction to fetch full files, regenerate
  cubes or submit work. Keep each main process's single-root archive/UUID even
  when one reviewed action publishes multiple scientific categories.
- Validate the handoff through the host app's canonical launch, not only by
  instantiating the common widget in a scratch notebook. Cross-app imports can
  expose generic `src` namespace collisions; package-relative imports and an
  isolated public bridge must preserve other apps' loaded modules.

## Measurement watchdog and Imaging

- Identify the watcher by folder, target ELN profile, measurement session
  and process identity. Trace detection, stored originals, the AS Imaging
  request, renderer, preview persistence and Gallery rendering independently.
  OpenBIS metadata or DSS file-list success alone does not test this path.
  Grouped DAT can produce fewer cards than original spectra. Match the
  actual adapter, layout and parameters before attributing a rendering error.
- Retry preview generation on the known dataset. Keep its originals when the
  preview fails. For DAT-group replacement, read back the new complete group
  before retiring its one verified predecessor. Preserve ambiguous legacy
  group identities for review.
- For a demo reset, stop the exact watcher and verify its exit and registry
  before the scoped, reversible ELN cleanup. Preserve source acquisitions
  and the reusable technical ACTIONS_COLLECTION. Entries in Trash may
  continue to reserve their project/code.
- When ELN login succeeds but the app stalls, inspect the actual pending
  AS/DSS call and process stack before blaming the provider or renderer.
  A Mac file bind can hang dependent Java classpath loading despite a
  healthy container badge. Preserve verified overlays and named state
  volumes. For the measured openBIS case, use the [volume migration guide](https://github.com/nanotech-empa/openbis-local-microscopy/blob/main/docs/migration-and-troubleshooting.md).

## Identifiers and Queries

The `openbis-records` package owns the [pyBIS lookup procedure](https://github.com/nanotech-empa/aiida-aiidalab-dev/blob/main/skills/openbis-records/references/pybis-lookups.md). When changing a query, test with duplicate display names, distinct space/project codes, and the actual record type. Profile server calls as well as returned labels: lazy wrappers can trigger a remote call for every row. Keep client-only markers separate from server properties.

## Export Identity and Shared Provenance

- Treat openBIS as the authoritative duplicate check. A local AiiDA extra may cache exported links, but it can disappear when a user imports or copies an AiiDA database.
- Define export identity at the scientific-result granularity needed by the schema. For split workflows, include a stable source UUID and a result role; reuse existing components and create only the missing components.
- Match shared `CODE`, `COMPUTER`, and `EXECUTABLE` objects before creating anything. Reuse a unique match; prompt the user to select or create when matching is missing or ambiguous. Never move an existing shared object between collections as part of export.
- Create relationships during object construction when the API supports it. Keep application-side markers separate from server properties.
- Treat multi-object exports as non-transactional unless rollback is implemented. Validate all reviewed cards before the first write. Reconstruct completion from server objects, links and dataset inventories; retry only missing components, including after a lost response. An unreadable inventory is unverified, not permission to create duplicates.
- The current preproduction simulation contract has scalar `WFMS_UUID`: one main process per `AIIDA_NODE` and archive. Manual N-root input becomes N reviewed unclassified results and N derived archives; never upload the original in addition. Validate the root on import. See the dated single-root contract in `../memory/topics/eln-openbis.md`; do not reintroduce retired `AIIDA_ROOT_UUIDS`.
- Split through a read-only archive backend, not by importing the entire source into the user's database. Preserve UUIDs and root call trees/data; do not traverse backward into unrelated creators/callers. Test shared inputs, chained data and nested calls, not only independent toy roots.
- Local extras are mutable annotations, not a reason to delete/recreate a scientific node or replace its already published archive. Explicit user concept selections override suggestions. Never silently clear an unavailable openBIS origin; first distinguish deletion from access, instance or network failure, then obtain specific approval for a backed-up narrow reset.
- For reviewed RESULT and DRAFT actions, resolve the ELN actor and the
  selected measurement/simulation permIDs. Confirm and read back the
  approved parent graph and ordered AUTHOR list under the server's actual
  assignments. Reconcile a retry against existing records before a write.
  Optional funding links use existing GRANT references selected by the user.

## Import and Download

- For cross-user lineage, record the original external object in standard
  `Data.source` before first store. Stored scientific attributes are immutable;
  do not retrofit them or overwrite the original source on later transfers.
  Editing/conversion does not automatically copy this field. Follow explicit
  provenance to the original ancestor and preserve the required archive inputs;
  retaining UUIDs alone is not a complete round-trip proof. Keep openBIS-specific
  resolution in its plugin, not in generic widgets-base.
- Native result adapters should retain the original CalcJob UUID and frozen
  model/source references, not manufacture an inline snapshot. Read only stored
  payloads and test single-root archive export without unrelated parent jobs or
  remote fetches. Repository streams may be packed/nonseekable: copy a bounded
  NPZ payload to a seekable temporary file before NumPy/ZIP readers require seek.
  Compare raw payload precision separately from serialized AiiDA attributes;
  do not alter scientific arrays to make rounded attributes match.
- Diagnose network reachability, including the user's VPN, separately from
  authentication and server state. A connection timeout does not establish a
  server outage or permission to clear origin metadata.

- Group selected simulation results by their unique archive/provenance object and import each archive once. Let AiiDA UUID deduplication restore the connected provenance graph.
- Importing an archive does not install missing AiiDA plugins, apps, viewers, codes, or credentials; report those as user-environment responsibilities.
- An unclassified simulation can still be importable when it links an AiiDA archive. A simulation without an archive is data-only and should expose its non-preview datasets for download instead.

## CDXML Reconstruction and Structural Search

- Treat connectivity reconstruction, drawing regularization, and duplicate
  search as separate stages. Geometry supplies evidence for a graph; it is not
  the graph itself. Never fix a missing edge by globally widening a distance
  cutoff when that could create unrelated bonds.
- For a geometry with explicit hydrogens, infer conservative heavy-atom bonds
  first, then solve bond orders under element valence and explicit-H
  constraints. Bond-length reference values may rank otherwise valid
  single/double assignments, but must not override valence. Surface plausible
  longer bonds separately for review.
- A review UI should let the user add or remove a selected bond and set or
  clear radical electrons. Re-run the valence solver after every edit and
  disable export while the edited graph has no valid valence assignment.
- When importing an existing CDXML, its typed chemical graph is authoritative:
  preserve elements, labelled/explicit H, charge, isotope, radicals and directed
  dative bonds. Validate chemistry before constructing coordinates; proximity
  must not add an absent bond or delete a required H. The agreed EMPA importer
  interprets single N/O-metal lines as coordination with a visible warning and
  source record, and never infers metal hydrides. Unsupported chemistry needs
  diagnostics rather than carbon substitution or a plausible partial model.
- CDXML should omit explicit hydrogen nodes when the intended drawing uses
  implicit hydrogens, while preserving their counts in the atom attributes
  used for chemical interpretation. For a periodic drawing, encode the repeat
  unit and crossing bonds explicitly and make the two bracket lips face the
  enclosed repeat unit.
- Regularize the two-dimensional drawing independently of the optimized ASE
  coordinates. Normalize arbitrary drawing units before applying physical
  bond-length limits; preserve the complete planar embedding, including fused
  rings. A pentagon between hexagons need not have equal angles. Fit the graph
  globally rather than independently forcing every ring into a regular polygon,
  and retain a light positional anchor so the topology is not arbitrarily flipped.
- Brackets are graphical guides, not a direct measure of the cell vector.
  Determine repeat membership and equivalences from all crossing bonds and
  annotated inner/repeat atoms. If the evidence is ambiguous, ask the user to
  select two equivalent sites in adjacent cells and validate the other crossings.
  Cleanup must preserve those equivalences and each H's parent ownership.
  Boundary resonance alignment must preserve per-site valence/H constraints;
  do not invent bonds or remove H to make an inconsistent repeat close.
- Preserve graph-required H in finite crowding too. Optional steric torsions
  construct a starting conformer within their documented scope; they are not
  energy optimization or proof of a global minimum. Preserve encoded stereo
  information and do not present an unconstrained model as its reconstructed
  stereoisomer. Calculation charge and spin remain explicit user inputs.
- Store reviewed imports with immutable original/reviewed CDXML documents and
  source/generation settings linked to the new structure. Recording reviewed
  coordinates is provenance, not an energy calculation; do not retrofit old
  stored nodes. Source mappings/hashes should distinguish later manual edits.
- Duplicate search must compare normalized chemical graphs rather than CDXML
  coordinates, atom IDs, bracket orientation, or the number of displayed
  cells. Keep periodic and finite representations in separate search classes
  by default. A periodic exact key can be checked with more than one canonical
  cyclic cover of its quotient graph to avoid collisions from a single cover.
- Report strict identity, normalized-parent equivalence, substructure, and
  fingerprint similarity as different match classes. Only strict identity is
  sufficient evidence of a duplicate. Treat a Morgan/Tanimoto result as a
  suggestion; the current prototype's useful UI range maps 0--100 to
  Tanimoto 0.75--1.00, based on user review of lower-scoring results.
- A read-only openBIS index may cache canonical descriptors and identifiers,
  but never credentials or raw authenticated requests. Restrict exploratory
  indexing to the intended instance, retain per-record parse errors, suppress
  noisy third-party logs during bulk parsing, and render the submitted CDXML
  coordinates for the query preview rather than an internal periodic cover.
  Reuse the shared typed graph/repeat reader in importer, PNG and search paths;
  version and invalidate descriptor caches when chemical interpretation changes.
- Treat openBIS as authoritative when a structural-search index is cached per
  AiiDAlab instance. Before each user-initiated search, compare a lightweight
  live manifest covering object identifiers, relevant structural properties,
  modification timestamps and CDXML datasets. Reuse an unchanged cache, prune
  deletion-only changes, and rebuild before matching when objects/properties or
  datasets changed. Force a full refresh immediately before creating a missing
  molecular concept. This check narrows but does not eliminate simultaneous
  duplicate creation; strict concurrency requires a server-side unique key,
  lock, or idempotency mechanism.
- Preserve the stored preview bytes and aspect ratio. For a maximum displayed
  side, compute both rendered dimensions from the source image, set both native
  image dimensions and layout dimensions explicitly, and do not upscale an
  image already below the limit; relying on one dimension plus browser `auto`
  can leave an ipywidgets image at its intrinsic size.

## Safe Test Cleanup

- Before deleting test exports, inventory the exact graph read-only: objects, attached datasets, relationships, owners, collections, and references from outside the test scope.
- Use exact permIDs or UUIDs, preserve shared software/computer/executable/material records, and prefer recoverable soft deletion. Delete attached test datasets and test objects only after validating the target set.
- Query again afterward to confirm the intended records are inactive and preserved shared records remain active.
- Never replay an old cleanup or schema-retirement manifest against a repopulated server. Snapshot exact values/assignments and protected state before an authorized retirement; verify unrelated objects/datasets afterward. A completed migration in memory is evidence, not an instruction to run it again.
- pyBIS `Things.response` may be a list or an `objects`/totalCount mapping. Normalize this at the boundary and verify retrieved counts before using an inventory for destructive planning. Trash receipts can list only top-level entries; verify authoritative totalSamplesCount rather than assuming flat-list length equals the deleted graph size.

## Credentials and Diagnostics

- Never store session tokens, personal access tokens, or raw authenticated request payloads in source, tests, logs, PR comments, or living memory. Redact diagnostics and rotate any credential exposed in chat or output.
- Server-generated request JSON can reveal the failing identifier shape, but capture only the minimal redacted evidence needed to explain the fix.
- Separate a property-serialization/edit defect from an upload transport failure. Identify the failed phase (local archive creation, chunk staging, registration), UTC interval, local file size/free space, and final server inventory. Successful small uploads do not establish large-upload health; BrokenPipe/CLOSE_WAIT alone do not identify disk space or a server configuration change.
- Capture allowlisted diagnostics rather than raw pyBIS request/error output: exceptions may contain authenticated payloads. Before running tests, inspect import-time side effects. In aiidalab-openbis, exclude the historical `tests/test_watchdog.py` upload demo from ordinary test/collection commands.
- Treat instrumentation of a concurrent upload as a possible timing change even when request bodies, worker counts, retry adapters and TLS settings are preserved. Locks, wrappers and flushed logs can alter thread scheduling. Describe a successful instrumented retry as evidence for that attempt, not as proof that the failure was fixed; use repeated controlled comparisons when causality matters.
- Verify tunability in the installed pyBIS implementation before exposing upload controls. In pyBIS 6.9.1.0rc1 the v3 chunk size is hard-coded to 10 MiB and the queue defaults to ten workers; changing either belongs in a dedicated, validated change rather than a diagnostic patch.
- A mandatory openBIS BOOLEAN accepts `false` as a supplied value. A binary checkbox cannot distinguish explicit false from an untouched default. When users must acknowledge Yes or No, use a no-default mutually exclusive control, block on no selection, and preserve No as valid.
- State diagnostic coverage precisely. A wrapper around the simulation-export callback covers every upload routed through that callback, not independent measurement/structure uploaders or external scripts. Give persistent logs an explicit retention policy before production.
