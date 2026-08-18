# Slack-derived AiiDAlab support history

- **Status:** Complete import with full-thread synchronization
- **Imported:** 2026-08-18
- **Source:** `#aiidalab` (`CHMSB675L`) only
- **Coverage:** 2019-04-03 through 2026-08-18
- **Newest top-level message read:** `1787053328.333489` (2026-08-18 13:42:08 CEST)
- **Reviewed:** 2,211 top-level messages and 2,709 replies in all 305 threads
- **Synchronization state:** [`../slack-sync-state.json`](../slack-sync-state.json)

## Durable patterns

### Diagnose by layer

Failed submission, waiting upload, app crash, missing result, and spawn failure have each originated in different layers. Separate UI/app, container/storage, AiiDA engine, SSH/computer, remote service, and scientific-input causes.

### Prefer read-only evidence

Start with free storage, AiiDA/daemon status, process tree and report, key mode, resolved SSH configuration, computer test, and live CSCS status. Stacking repair, replay, reinstall, and key replacement obscures evidence.

### Preserve provenance and remote work

A failed viewer or retrieval does not prove data loss. Old results have become temporarily inaccessible after app upgrades while remaining in AiiDA. Remote calculations have completed while retrieval stayed stuck. Inspect before deleting or resubmitting.

### Separate individual and site incidents

When several users fail together, investigate maintenance, login nodes, scheduler state, storage migration, and platform releases before changing individual keys.

### Treat exit codes as contextual

Codes including 303, 309, 390, 401, and 501 appeared across different process classes. Interpret only with the class, tree, deepest failed child, and report.

### Require scientific context

The corpus covers nanoribbons, CP2K surfaces, QE, Raman, STM/STS, AFM, PDOS, Bader, adsorption, spin, and gas/substrate models. Advice is system- and objective-specific. Use it to formulate checks, not automate scientific choices.

## Dated verified incidents

- **2023–2026 SSH transitions:** several incompatible key/MFA procedures succeeded in their own periods. Current policy must be checked.
- **2024 computer/allocation migrations:** old replay advice failed until computers and codes were recreated.
- **2025 AiiDAlab migration:** setup changed through an individual migration. Personal schedules and identifiers were excluded.
- **2026 Daint scratch migration:** an old work directory blocked jobs until maintained computer configuration changed.
- **2026 container cleanup regression:** a startup cleanup command caused spawn failures and was fixed upstream; it is not a user cleanup recipe.
- **2026 storage cases:** timeouts sometimes correlated with full storage; a similar case recovered after restart with free space. Measure rather than assume.
- **2026 QE compatibility:** upgrades could break old result panels without losing provenance. Manual resource selection or a known-working version helped in specific cases.

## Superseded

- Exact historical key generation, certificate duration, and MFA steps.
- Legacy Daint hosts, allocations, code labels, scratch paths, and uenvs.
- Old app pins and one-off dependency commands.
- Generic deletion of SSH keys or temporary files.

Retain these only to explain history. Do not execute without current verification.

## Open knowledge gaps

- Convert screenshot-only reports into reviewed text signatures.
- Link every supported workflow to current documentation.
- Define administrator thresholds and escalation paths for storage, daemon, database, and platform incidents.
- Designate authoritative current CSCS key/device-login documentation.
- Maintain a reviewed compatibility matrix for rendering older results.

## Update history

- **2026-08-18:** Re-scanned the complete channel and every thread; one new top-level message added no reusable support conclusion, and the synchronization checkpoint was advanced.
- **2026-08-18:** Completed full-channel import and created anonymized patterns, safety rules, provenance, and supersession guidance.
