# Release and installation preflight

Run this executable gate before PR-fix development or acceptance on an assembled
AiiDA/AiiDAlab application. After a runtime failure, read-only reproduction and
focused remediation on verified latest canonical source may continue under the
existing authorization and freshness rule. The old runtime stays unqualified.
A failure does not authorize updating packages,
switching branches, changing services, or modifying scientific state.

## Establish the expected release

Reconstruct the intended stack from the canonical release plan, user decisions,
current component PRs and their maintained owners. Use the existing upstream
freshness/topology procedure. Record immutable component heads, parent-fix content
proof, assembly heads and downstream declarations. Do not generate expectations
from the installed checkout or its current file hashes.

Create a local decision JSON with schema 1, a name, `expires_utc`,
`expected_items`, and `components`. Each component and PR item must state
`include`, `held`, `deferred`, `frozen`, or `uncertain`, with decision evidence.
Mark required items explicitly. Required uncertain, missing or partial content
cannot pass. A held or excluded item needs its recorded reason; an unmerged PR
is not automatically missing. An empty scope inventory or a release with no
included required component fails. Keep a frozen compatibility line outside the
modern candidate.

For each included component, specify:

- `canonical`: existing reference repository, full immutable `commit`, and
  evidence from the canonical owner/PR decision. This is the development source.
- `runtime_root`, `source_patterns`, and `expected_head` where a checkout is
  deployed. Select all relevant implementation, data, entry-point, packaging and
  regression sources. Restrict patterns to the component rather than scanning
  all of site-packages. A known test-data directory can be selected explicitly.
- `imports`: module name to expected absolute origin. Resolution uses the target
  interpreter without executing package initialization.
- `declaration.file`: canonical `setup.cfg` or `pyproject.toml`, with explicit
  `deployment: checkout` or `deployment: wheel`, and
  `distribution`: installed package name, expected version and applicable
  `direct_url_commit` or `editable_root`. Canonical declarations, checkout
  declarations, installed Requires-Dist metadata, and actual import resolution
  are independent checks. A checkout declaration is always verified even when
  source patterns omit it. A wheel uses the canonical declaration for installed
  metadata comparison without requiring a checkout packaging file beside the
  package. An editable installation can retain stale metadata.
- Optional `reviewed_overlays`: exact file, current `canonical_base`, canonical
  `before_sha256`, reviewed `sha256` and review evidence. An approval against an
  obsolete base is rejected. Never approve all dirty files as one snapshot.

`content_status` may be `verified`, `partial`, `missing`, or `uncertain`. Required
components/items must explicitly be verified; an omitted status fails. The verifier cannot decide human release
scope or prove semantic preservation by itself. Review that evidence before
marking an item verified. Set evidence expiry to a short campaign window and
refresh it when the intended upstream stack changes.

### Completeness and explicit exclusions

Matching current `main` proves identity, not that every agreed feature reached
that branch. Reconcile original runtime inventories, preserved branches and
recorded decisions by functional group: introducing PR, current owner,
replacement/retirement evidence, selected content and tests. Missing paths or
entry-point names are candidates for this review, not a restoration list. A
research/XPS branch may carry general fixes; review those deltas individually.
Preserve accepted modern features without reviving deferred research workers.

Keep every expected PR represented exactly once, including held/deferred items.
Recheck inherited preview decisions against later user instructions. An open
upstream PR must not remain marked required/included merely because an earlier
fork contained it while the selected official release does not. In the November
2026 campaign this affected widgets-base820; the runtime was already the correct
official release, and only the old inclusion claim needed correction.

Keep development freshness separate from release compatibility. Develop a fix
on current canonical main/master, and check consumers against selected supported
official dependency artifacts. An explicitly approved unreleased candidate may
be GUI-qualified at its exact SHA, with its needed API, review owner and missing
official release recorded separately. It is not a permanent branch/commit
substitute in final published requirements. Maintainer review holds remain in
force unless that specific repository's owner explicitly authorizes otherwise.
Technical administrative access alone is not that authorization.

## Execute and retain the receipt

Use the exact Python environment that will run the application:

```bash
python -B scripts/release_preflight.py build decisions.json --output expected.json
python -B scripts/release_preflight.py check expected.json --output preflight.json
```

Build reads immutable Git objects, not working files. Check rebuilds those
expectations to reject a manifest rewritten to bless installed bytes. It checks
file presence/content, unexpected source, checkout heads, import origins,
installed metadata and source pins separately. It performs no fetch, application
import, AiiDA profile access, installation, restart or scientific operation.
Only the explicitly named report/manifest output is written. Keep local paths
and campaign receipts out of public PRs.

Require a zero exit status and `status: PASS`. A report of installed self-identity
or a green component test is not a substitute. On FAIL, retain the discrepancy
report. Focused remediation can be prepared on verified current canonical source
under existing authorization. Keep the old runtime and its whole-file candidates
out of that development base. Acceptance waits for a reconciled reviewed
composition and a passing receipt. The preflight does not grant installation or
service-control permission.

Put the manifest and source fingerprints, report path, Python executable,
canonical component/assembly identities and approved overlays in every test or
review handoff. Acceptance is scoped to that fingerprint. Keep old results and
their original source identity when qualification is invalidated.

Before resuming or declaring a case qualified, compare its prior receipt:

```bash
python -B scripts/release_preflight.py check expected.json --baseline preflight.json --output resumed.json
```

A relevant source, installed metadata, import-origin or manifest change rejects
the old qualification, even if the new source separately passes its updated
manifest. Run fresh kernels/pages and the affected acceptance after the new
composition is reviewed. Do not transfer PASS to a new assembly implicitly.

Reassess affected evidence before submitting new science. Compare actual prior
GUI/native cases, source methods, native inputs and data identities; a new
fingerprint or a stale pending checkbox alone is not a reason to repeat a
calculation. Keep the original evidence fingerprint and record why it remains
applicable, needs a GUI-only retest, or needs genuinely new native evidence.

For a policy-only decision correction, preserve the old manifest/receipt and
prove all canonical file maps, imports, declarations, metadata and actual source
fingerprint unchanged. Derive and check the corrected manifest from the explicit
decision. This does not relabel old observations or require new native jobs.
For a source change, use fresh kernels/pages for affected controls even when the
package imports from an editable checkout.

## Example decision shape

This is a schema illustration, not a ready release manifest:

```json
{
  "schema": 1,
  "name": "Reviewed modern candidate",
  "expires_utc": "2026-11-12T00:00:00+00:00",
  "expected_items": ["owner/app#123"],
  "components": [{
    "id": "app",
    "decision": "include",
    "required": true,
    "content_status": "verified",
    "evidence": ["release decision URL or local audit reference"],
    "items": [{"id": "owner/app#123", "decision": "include", "required": true,
               "content_status": "verified", "evidence": ["reviewed PR and content proof"]}],
    "canonical": {"repository": "/path/to/reference/repo", "commit": "full-40-character-commit",
                  "evidence": ["canonical commit/PR URL"]},
    "runtime_root": "/path/to/deployed/repo",
    "expected_head": "full-40-character-commit",
    "source_patterns": ["app_package/*", "*.ipynb", "setup.cfg", "tests/*.py"],
    "imports": {"app_package": "/path/to/deployed/repo/app_package/__init__.py"},
    "declaration": {"file": "setup.cfg", "deployment": "checkout"},
    "distribution": {"name": "app-package", "editable_root": "/path/to/deployed/repo"}
  }]
}
```

Validate changes to the preflight with synthetic temporary repositories,
distribution metadata and shadow imports. A matching fixture must pass. Stale
source, a different imported tree, stale installed metadata and an unreviewed
overlay must fail. Also run it read-only on the actual candidate; a known stale
candidate must fail. This validation does not run application acceptance or
scientific jobs.
