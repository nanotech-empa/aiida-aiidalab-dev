# ELN and openBIS Integration

- **Status:** Legacy ELN 0.1.5 remains published immutably. The modern openBIS STM demo, archive import, native PythTB export and reviewed publication actions have merged source and dated acceptance evidence. Local demo schema and production publication are distinct.
- **Last updated:** 2026-12-02
- **Latest handoff:** [December 2 experiment selection and local acceptance](#december-2-experiment-selection-and-local-acceptance), following the [November microscopy and import handoff](#november-2527-openbis-microscopy-demo-and-assistant).
- **Campaign verification:** 2026-11-14 for the current source/PR/release inventory and recorded November11–14 acceptance. Historical native/GUI evidence keeps its own source fingerprint; this memory update runs no scientific acceptance.
- **ORCA continuation verification:** November 11 for shared-export PR153's head/draft state; November 7/8 local adapter evidence retains its date. No new live export/schema test is claimed.
- **Current verification:** 2026-11-06 for the ORCA export companion heads, installed review, legacy v0.1.2 and held-stack status below. Earlier numerical, schema and browser evidence retain their own dated source and limits.
- **CDXML verification:** 2026-10-12 for current PR/pin and installed-source state; the affected consumer and integrated notebook tests were performed October 11. Earlier live-openBIS/browser evidence retains its dated scope.
- **Latest verification scope:** 2026-10-09 for the CDXML component recovery, installed test sources, runtime boundary and validation; 2026-09-26 for the stable legacy release, exact refreshed PR heads/bases/draft state, merge regressions and dependency-test limitations. September 25 dev205/browser evidence below applies to its dated head, not automatically to the refreshed stack.
- **Last verified:** 2026-10-09 for the CDXML component recovery, installed test sources, runtime boundary and validation; 2026-09-25 for draft nanotech-empa/aiidalab-openbis#133 and the installed app at `ded3d24`, its focused/full tests, dev205 end-to-end molecular creation test, preview scaling and live-manifest cache synchronization; 2026-09-23 for nanotech-empa/aiidalab-openbis#128 AQE 4/AQE 5 compatibility at `a923dd46`, nanotech-empa/aiidalab-openbis#132 divergence, export-UI order and startup profiling/validation, and the original CDXML reconstruction/search inventory; 2026-09-16/17 for live multi-root/large-upload evidence and dev cleanup receipts; earlier dated records below retain their original validation scope
- **Related topics:** [platform and repositories](aiida-aiidalab-platform.md)

## December 2: experiment selection and local acceptance

The shared exporter routes a calculation to an openBIS **EXPERIMENT**.
Resolve it within the target ELN by project and identifier/permID. A selected
physical SAMPLE can supply context but cannot identify the destination
experiment or create a scientific parent link. Opening the native review with
no experiment is supported; publication is a separate action. Result type and
stored provenance determine the scientific links. Optimization links the
input model to the optimization and final model; a minimum-energy path has
both endpoints and at most its direct predecessor. This supersedes the
sample-as-destination wording used in the initial GUI handoff.
[Shared exporter](https://github.com/nanotech-empa/aiidalab-openbis/pull/170) ·
[ORCA review](https://github.com/nanotech-empa/aiidalab-orca/pull/86).

The [model/SCF export correction](https://github.com/nanotech-empa/aiidalab-openbis/pull/171)
preserves PythTB provenance and distinguishes fixed-ion QE from a geometry
optimization. For hBN the precursor contributed its archive, the sole scientific
result was band unfolding, its stored NPZ matched byte for byte and a repeated
GUI export preserved the graph/datasets. A Si ionic relaxation supplied the
positive optimized-geometry preview control. The returning
[ORCA viewer](https://github.com/nanotech-empa/aiidalab-orca/pull/87) and
[import link](https://github.com/nanotech-empa/aiidalab-openbis/pull/173)
were checked with a reused local workflow and matching optimized XYZ; this
case did not exercise a new cross-profile import.

The [AFS resolver](https://github.com/nanotech-empa/aiidalab-openbis/pull/172)
passed local demo checks for empty/populated owners and a checksummed worker
download. Production endpoint, permissions and an actual checksummed transfer
remain site acceptance items. Dataset-store access alone does not verify AFS.
The [microscopy bootstrap](https://github.com/nanotech-empa/openbis-local-microscopy/blob/46f7fe12dd0c4f339c0cc9ed8ced3f5aaee08726/docs/inventory-bootstrap.md)
documents the two demo accounts and how to preserve existing inventory
visibility. Collection paths are in `fixtures/local-schema.json`; example
objects and relationships are in `fixtures/inventory.json`.

## November 28: export and schema publication audit

Fresh GitHub/default-branch inspection confirms that
[nanotech-empa/aiidalab-openbis#156](https://github.com/nanotech-empa/aiidalab-openbis/pull/156)
and [nanotech-empa/aiidalab-openbis#157](https://github.com/nanotech-empa/aiidalab-openbis/pull/157)
were squash-merged on November15 as `a6c6618d6a619e01db64088851d2faeeebc5195e`
and `f29517480072e55d9edd78bfeef3c3e2ae859203`; both remain in current master.
Fabio's Markdown convention and authorship were retained and reconciled with
the implemented schema. The associated app changes are all merged in the
[sixteen-PR assistant audit](aiida-aiidalab-platform.md#november-28-assistant-chat-publication-audit).

Supported automatic model exporters use MODEL_HAMILTONIAN, with spin, Hubbard,
tight-binding, Wannier or general model information separate from the solver
method (including ED/DMRG). ORCA analysis/preparation/state families use
ELECTRONIC_STRUCTURE with explicit subtypes where no existing specialized
category fits. Saved graph/spectrum previews and immutable result snapshots
travel with the export. Unclassified remains an explicit manual fallback,
not the automatic category for supported simulation cases.

The shared assistant reused Fabio's typed laboratory query semantics while
retaining his legacy notebook for comparison. Do not confuse that initial
integration with complete feature parity. The later archive-import handoff is
recorded in the [November25–27 continuation](#november-2527-openbis-microscopy-demo-and-assistant).

New classification rules do not silently relabel old published objects or
provision every server. The November15 scientific-chat test found the original
spin-model export still labelled Unclassified. This audit verifies publication
of the implementation, not a later migration of that record or renewed live
server acceptance; no openBIS object was written. Historical statements below
that describe earlier automatic ORCA exports as Unclassified retain their
original dates and are superseded by this merged classification work.

## November 25–27: openBIS microscopy demo and assistant

**Schema and inventory.** The target is the current
[openBIS schema Markdown](https://github.com/nanotech-empa/aiidalab-openbis/blob/master/docs/openBIS_schema_documentation.md).
[OpenBIS #164](https://github.com/nanotech-empa/aiidalab-openbis/pull/164)
merged at `0a79c06`: products and precursor concepts use MOLECULE in their
respective collections, while SUBSTANCE represents a physical vial or batch.
The demo includes MEASUREMENT_SESSION and IMAGING_DATA. The migration copies
reusable inventory, inventory files and their reference links. Prior
experimental runs, derived samples and results remain on the source.
Custom type and collection metadata drive the AiiDAlab selectors. Intact
inventory rows can coexist with an empty material picker when classification
metadata for the three substrate families, actions, instruments or components
is missing. The approved local schema repair restored those classifications.
The Inventory and Stock menus depend on effective ELN settings separately.
[OpenBIS #161](https://github.com/nanotech-empa/aiidalab-openbis/pull/161)
rejects blank sample names before writes and edits old unnamed samples by
permID.

For a modern AiiDAlab instance that needs the unreleased reusable importer and
**Configure ELN**, the verified source reference from the separate setup chat
is [ELN #93](https://github.com/aiidalab/aiidalab-eln/pull/93) at
`fec283aa85d192b428fd42edc38dd47a8f74eefa`. The app installs with
`aiidalab install --yes "aiidalab-eln@git+https://github.com/aiidalab/aiidalab-eln.git@fec283aa85d192b428fd42edc38dd47a8f74eefa"`
and provides `apps/aiidalab-eln/eln_configure.ipynb`. Check an official
release for the required implementation before pinning source. On
November 27, the latest published release was still the separate legacy
[v0.1.5](https://github.com/aiidalab/aiidalab-eln/releases/tag/v0.1.5).

**Measurement and simulation paths.** Experimental data uses the persistent
openBIS directory watchdog and the AS Imaging service. In the full rehearsal
five SXM and fifteen DAT acquisitions produced twelve Gallery cards: five
maps and seven DAT groups. Historical preview restoration, a fresh automatic
SXM/DAT worker test and the later live retry/group replacement run each have
separate evidence. The before/after uploader replay yielded identical request
descriptors on the same server. A grouped experimental DAT under
`original/default/` rendered. The original wave of synchronized preview
errors remains unexplained. [OpenBIS #167](https://github.com/nanotech-empa/aiidalab-openbis/pull/167)
merged the bounded preview retry and safe DAT-group replacement at `c77456b`;
the live trial verified three cards, a replaced compatible DAT group and a
clean diagnostic worker stop.

A separate simulated SXM exposed a flat-file adapter constraint. The normal
simulation export uses the app-owned layout accepted by the existing adapter.
[OpenBIS #163](https://github.com/nanotech-empa/aiidalab-openbis/pull/163) and
[Surfaces #368](https://github.com/nanotech-empa/aiidalab-empa-surfaces/pull/368)
merged STM/STS microscopy export. The base export carries the AiiDA archive
and reviewed provenance into an experiment. Include microscopy files only
from the viewer's explicit selection. The queue can retain a map alone,
STS points as dI/dV versus bias, or STM profiles versus distance. Existing
SPM_SIMULATION records receive only newly selected DATs. For SXM, preserve
constant-isovalue topography or constant-height values, native units and
periodicity when interpolating an oblique grid onto the export rectangle.
See [STM/STS semantics](cp2k-spm-skew-cells.md#november-2427-stmsts-microscopy-export).

**Local deployment and recovery.** The demo uses one openBIS server with two
independent AiiDA profiles. A post-login failure on both browser profiles
was traced to AS → DSS `eln-lims-api/isFileAuthUser`, blocked while its
Java child opened a plugin JAR from a Mac gRPC-FUSE bind mount. Both that
JAR and the plugin-properties bind blocked kernel reads; the underlying
gRPC-FUSE trigger is unknown. Moving the full core-plugins tree, exact
overlays and matching Nanonis venv to a Docker-managed volume retained
the existing image and state volumes. Both fresh browser logins and Gallery
previews passed after recovery. The private deployment guide, the presented
workflow and the 15:18 English film are published. Reproducing the verified
demo requires a separately supplied JAR and venv. The JAR's precise upstream
source/revision and redistribution rights remain unverified. A fresh
installation with stock Imaging remains a distinct acceptance test.
[Deployment guide](https://github.com/nanotech-empa/openbis-local-microscopy)
and [One Molecule, Two Scientists](https://github.com/nanotech-empa/openbis-local-microscopy/releases/tag/demo-v1).

For repeated takes, stop and verify the exact monitor before touching its
openBIS records. Reuse the same source acquisition folder and immutable bytes.
Keep the utility ACTIONS_COLLECTION active and empty between takes. A
recoverably deleted fixed-code collection still reserved its project/code in
the database, causing the next process save to roll back. Restoring only
the exact empty collection resolved that case. Preserve shared inventory,
code/computer records, source calculations and out-of-scope Trash entries.

**Assistant, import and publication.** The existing GUI owns archive import
and produces the receiving instance's result link. The assistant's role is
to find the correct saved simulation and pass its exact permID to that GUI.
[OpenBIS #165](https://github.com/nanotech-empa/aiidalab-openbis/pull/165)
and [assistant #15](https://github.com/nanotech-empa/aiidalab-ai-assistant/pull/15)
implement preselection and handoff. The typed search and incomplete Codex
diagnostic were subsequently merged as
[openBIS #169](https://github.com/nanotech-empa/aiidalab-openbis/pull/169)
`8de9876e5da9e56dc7a644449cb519f29ce6f19a` and
[assistant #20](https://github.com/nanotech-empa/aiidalab-ai-assistant/pull/20)
`4f3f1f8693d7a006aad7589dbaf4bc2bb6addf18`. Real Edge two-turn evidence
found phenalenyl/Au(111) and opened the preselected import form. A separate
brokerless import preserved the STM workflow UUID and displayed its
topographies. On November 27, the live Edge imports still pointed to
openBIS `789123b` and assistant `f60d651`. Align both together if deploying;
verify the fresh kernel's actual revisions and retain the completed
functional evidence.

[OpenBIS #168](https://github.com/nanotech-empa/aiidalab-openbis/pull/168)
and [assistant #18](https://github.com/nanotech-empa/aiidalab-ai-assistant/pull/18)
add reviewable RESULT and DRAFT writes. Link MEASUREMENT_SESSION and selected
SPM_SIMULATION records as parents of RESULT, and link DRAFT as a child of
RESULT. Store ordered AUTHOR references on DRAFT and verify their readback.
Resolve the ELN identity independently of the model login. Normalize scalar
and list forms of object-list properties such as AFFILIATIONS. Funding is a
user-selected optional reference to an existing GRANT when allowed by the
server. The demo's PREMISE entry is ordinary inventory; no project-specific
default belongs in app code. The final paired runtime check on Edge and the
receiving instance verified preselection and both confirmation previews.

## November 18: native PythTB export and real server review

The unpublished state described below was superseded by
[openBIS #159](https://github.com/nanotech-empa/aiidalab-openbis/pull/159),
merged as `4e3b0c5`. The original evidence retains its stated scope.

The complete native PythTB/openBIS integration is a **local unpublished
candidate**, not the deployed canonical adapter. Source/worktrees, ten actual
GUI/native results and the two Wannier jobs are recorded in the
[platform continuation](aiida-aiidalab-platform.md#november-18-native-pythtb-mfh-wannier-and-stored-openbis-candidate).
The openBIS worktree is
`/home/jovyan/work/openbis-native-pythtb-20261118`, based on
`6d54314d52c041be2e1be5c0699c24784056b0b1`. Its companion PR/merge and normal
source installation are still pending; existing PythTB PR8 does not yet contain
the complete candidate.

The native adapter reads the original `empa_tb.calculate` CalcJob and frozen
model/source references. It records Code, Computer, worker base and separate
postprocessor identities; it does not turn native results into inline snapshot
processes or infer identity from formula alone. Saved effective PBC and parent
model/density references are part of the result contract. Bands map to
BAND_STRUCTURE, occupations to CHARGE_ANALYSIS, levels/orbitals/Wannier to
MODEL_HAMILTONIAN. No fictitious global gap or ab-initio total energy is added.
Non-convergence remains explicit, including parser exit302.

Raw NPZ precision is authoritative for numeric comparison; serialized AiiDA
attributes can round values. Packed repository streams require a bounded
seekable temporary copy for NPZ/ZIP access. Two actual single-root Wannier
archives were created/read and exported without requiring the parent process
or any remote fetch, using their frozen inputs. Ten focused export tests pass;
427 other cases pass with two unchanged legacy collection failures separately
recorded. Native data, original model files and Codes were preserved.

The server timeout was the user's inactive VPN, not evidence that openBIS was
down. After VPN restoration on November 18, the configured development server
returned its normal302 and **real browser export review passed** for benzene,
MFH and direct Tigu Wannier results. The existing project/collection were
selected through the UI. Benzene showed three reviewed cards (levels plus two
orbitals); MFH and direct Wannier each showed five correctly linked cards.
Converged/model/Code/Computer/worker/comment fields and actual previews matched
stored data. **Export was not clicked: no server object/archive was published.**
This removes the earlier reachability hold only; it is not live-write evidence.

The actual shared-assistant registry loaded updated `pythtb.workflows` and
`openbis.laboratory` guides (SHA256 a7e484da74b86fdd7d719e7bbdf57936b9ff4a4cc51812d33973ea5f5f9fe7cc
and 598f7260f5f48a374e6e806fd613c1ea78205499ccb59fd4695978a71cf40b3c).
That proves guide discovery, not an LLM provider response. Private reports live
under `PYTHTB-UNIFIED-GUI-20261118/OPENBIS-NATIVE-EXPORT/`, especially
`AFTER-VPN-GUI-EXPORT-REVIEW.json`, `AFTER-VPN-PREFLIGHT.json` and
`FINAL-AI-GUIDE-REGISTRY.json`; native/archive reports are in its sibling
`NATIVE-WANNIER/`. Commit/review both source candidates before delivery, and
refresh setup/catalog against the actual final worker commit/capabilities.

## November 16–18: cross-user lineage and upstream review status

The required case is Alice importing molecule M from openBIS, calculating and
exporting, then Bob importing its AiiDA archive into a different database and
calculating/exporting again with an automatic link to the original M. No
duplicate molecule or forced manual reselection is intended. UUID preservation
alone cannot prove this round trip: required external identity and ancestor
provenance must be retained.

In [widgets-base PR820](https://github.com/aiidalab/aiidalab-widgets-base/pull/820#issuecomment-6920220033),
Edan asked to keep generic widgets free of ELN/openBIS-specific logic. Standard
`Data.source` before first store is the proposed original external-object
record; later transfers must not overwrite it. Additional associations belong
in plugin metadata. `user_modifications` preserves edit provenance, but edits/
ASE conversions do **not** automatically inherit `Data.source`. Resolve the
original ancestor where appropriate and test import/conversion/pre-store edits
and cross-database archives. Stored attributes cannot be retrofitted. Edan's
[later reply](https://github.com/aiidalab/aiidalab-widgets-base/pull/820#issuecomment-6924001383)
supports the direction while noting the propagation limit. This remains a
design/round-trip validation follow-up, not a completed implementation.

Fresh November 18 GitHub readback: PR820 remains open at
`f2773b82017d503c40751f9c082f941eef83ee33`. **PR832 is now merged**, by
`yakutovicha` on November 16, reviewed head
`2ff286f867368ceb2409284fb7f25a146291d029`, squash
`1c29d28c4e0dc19765fa4bc78a155cf9dc68771d`. Its same-node geometry/representation
reload regression and the old local overlay provenance are historical evidence,
not new failures to reproduce. Latest official release is still **v3.0.1**;
no unreleased install or private-cache workaround is implied. This supersedes
the November 14 statement that both PRs were awaiting review.

The shared-assistant baseline integration is merged, but scientific/eval
[assistant PR4](https://github.com/nanotech-empa/aiidalab-ai-assistant/pull/4)
remains draft at 23a762bd. Its 14 actual app-chat conversations and 154 isolated
tests do not authorize openBIS writes or prove generic SSH recovery. See the
[platform handoff](aiida-aiidalab-platform.md#november-1518-other-chat-assistant-review-and-research-handoffs).
The older migration proposal below remains useful provenance; do not read it
as the current merge state of all assistant work.

## November 12–14: published compatibility release and modern integration

**Supersedes the earlier Fabio-held modern-stack status for the current
campaign.** Fabio approved and merged ELN #95 to
`729108927ff72cf7202dbb1b9cc69b3bf626e712`. On the user's explicit instruction,
official **ELN v0.1.5** was published from that reviewed merged tree before the
modern integration. Annotated tag 8ae7a481 targets 729108; publisher and tag CI
succeeded. GitHub/PyPI wheel and sdist SHA/size matched, 26 artifact checks passed
and eight package sources matched. Setuptools setup.cfg/egg_info normalization
was documented rather than mislabelled source drift. The earlier hosted
Python 3.9.25/core 2.6.3 recipe was not an available disposable local environment;
do not claim a new published-wheel runtime test that was not run. Shared legacy
guide/constraints update backend #243 merged 5bac4301; immutable compatibility
artifacts and other frozen legacy releases were preserved.

Modern ELN #93 was refreshed on 729108, 11 tests passed on Python 3.12/core 2.9.4/
official widgets-base 3.0.1, and the user explicitly exercised repository-owner
authority for this one merge. It was squash-merged to
`fec283aa85d192b428fd42edc38dd47a8f74eefa`; that exception did not lift any
external widgets-base review hold. Modern ELN still reports 0.1.5 metadata but
has different content from immutable legacy 0.1.5 and needs a distinct modern
release; never retarget the old tag/artifact.

OpenBIS #128 refreshed the modern implementation onto the then-current official
legacy master while preserving Fabio's #145–152 synchronization/instrument/
measurement work. The reviewed squash merges are #128 (`63c20c79`),
#132 (`1dbe7a0`), #133 (`ab6cdd30`), #153 (`6cf9b7e0`) and #154 (`27aec550`).
PR #154 is the stored optical/NTO export companion to ORCA #41; it is explicitly
included, with stored-only/no-remote-fetch boundaries. Parent PRs #114/#120/#123–127
were closed only after preserved-head module/content proof of incorporation.
No production schema/chemistry publication or live-server write was implied.

Metadata followups aligned modern scientific dependencies to supported official
ASE 3.29.0, scikit-learn 1.9.1, RDKit 2026.9.2 and official pyBIS 7.0.0rc6, plus
the tested real LangChain/provider API and Langfuse 5.2.0 callback line. Real SDK
imports/no-argument CallbackHandler, 390 tests without unused-provider mocks,
normal pip check and source/import/declaration preflight passed. Qualified
openBIS main is `8ee85327a0006b2c8bf68932537a5fe620899f5a`.

### Normal pyBIS installation and review boundaries

Official pyBIS 7rc wheels accidentally package 31 top-level dependency test files,
two colliding with other packages' generic tests. Clean official 6.9 lacked that
packaging mistake, but switching API lines or inventing a private prefix solely
for unused dependency tests was an unnecessary detour. Carlo explicitly chose
normal official 7rc6 pip installation with a tiny exact overlap backup/rollback.
No custom binding, vendor patch, silent downgrade or upstream fixed-release wait
was imposed. The current app imports ordinary global pybis 7. Actual runtime
collisions would need their own impact diagnosis; all owners use the same rule.

As of November14, external widgets-base #820 (origin preservation) and 832
(same-node explicit reload) were open, review-held and uninstalled on official
3.0.1. PR832's later maintainer merge is recorded above. An inherited 820
preview inclusion claim was corrected to held on November 14, preserving 387
decision rows and identical actual source. Sasha was already requested on both;
one authorized reminder is linked in the platform topic. Do not reintroduce the
old f2773b82 fork pin or private reload overlays while refreshing modern apps.

[openBIS 156](https://github.com/nanotech-empa/aiidalab-openbis/pull/156),
head `d64dfaa6759fa841f1724fbd3a0e416b3dcbbce3`, is Fabio's new two-Markdown
documentation proposal. On November 14 it was open, had no reviews and was
reported nonmergeable. It was inventoried, not automatically merged or installed.
Older openBIS proposals remain semantic-review candidates, not automatically
retired from missing method names. Assistant feature migration below remains
deferred; shared-source hosting/license publication did not switch the live UI.


## Shared assistant migration audit (November 13, 2026)

Read-only source comparison found complementary implementations. Fabio's
`ai_agent/tools.py` contains domain-specific queries for objects by identifier,
name and date; substances, crystals, two-dimensional materials and reaction
products; sample provenance and measurements; simulations related to molecules,
crystal concepts and reaction products; document retrieval; and an openBIS-to-
AiiDA simulation import. Its LangGraph wrapper supports OpenAI/Gemini but keeps
memory in-process, reads credentials from environment variables, creates a
global openBIS session at import time and includes a write/import tool. The
focused tests currently cover molecule-parent and substance matching only.

The shared assistant's `openbis.py` instead has six bounded, credential-redacted
read-only capabilities: connection status, schema inspection, paginated search,
recent activity, versioned guide retrieval and links into the existing GUI. It
uses the standard ELN configuration, one client per operation, same-origin TLS,
server-side filtering where available and a transport that rejects non-read
methods. It does not yet reproduce Fabio's typed material/sample/provenance
queries or import operation.

Therefore replacement is feasible but parity is not yet established. Preserve
Fabio's domain semantics as tested app-owned query services, normalize their
results to plain JSON, remove global sessions and N+1 lazy-object traversal,
and register read-only operations with the shared assistant. Keep simulation
import and all other mutations routed through the existing reviewed openBIS GUI
until a separately designed, explicitly confirmed action contract exists. Test
parity against representative inventories and relationship graphs, including
pagination, permissions, missing links, duplicate names, chemistry identity and
error redaction, before switching the notebook UI. The currently dirty
`feature/product-cxsmiles` checkout contains unrelated export work and must not
be used as the migration implementation worktree.

## November 7–11: ORCA CASSCF and correlation export continuation

The ORCA bridge #38 is merged. Shared
[openBIS #153](https://github.com/nanotech-empa/aiidalab-openbis/pull/153)
is still **OPEN / draft**, head `91aa03e77bac9df71e0049193d1441b8d83aca6b`,
base `feature/product-cxsmiles`, rechecked November 11. Existing parent-stack/
Fabio merge gates remain; no merge or live server action is authorized here.

The adapter/schema continuation includes CASSCF's complete optimized-reference
state/weight/readback record and SC/FIC/DLPNO-NEVPT2/CASPT2 reference/correction/
total-energy tables. CAS data remain labelled `UNCLASSIFIED_SIMULATION` with
`METHOD_FAMILY=CAS`; natural-orbital cubes use `SPM_SIMULATION`, without inventing
a KS eigenvalue DOS. Both normative schema documents accompany the change;
existing objects/properties suffice, so no server schema mutation is implied.
The whole-entry exporter still receives the geometry/SCF workflow UUID and
uses only data already retrieved into AiiDA. External GBW/full cubes remain
external; export performs no transport, retrieval or scientific job.

The recovered November 7 draft records 21 focused adapter/bridge/scope checks
and discovery of 19 completed workflows in its allyl entry. Its enlarged
browser check timed out and the configured destination probe returned
ConnectTimeout; neither establishes live export acceptance. No new live
openBIS upload was performed during the later GUI/scientific acceptance.
The noncontiguous-CAS work does not newly qualify shared-export/import round
trips for those prepared references. See the
[current ORCA scope](aiida-aiidalab-platform.md#november-710-orca-gui-acceptance-and-noncontiguous-cas).

## Repository Map

- ELN connector app: [`aiidalab/aiidalab-eln`](https://github.com/aiidalab/aiidalab-eln)
- openBIS app: [`nanotech-empa/aiidalab-openbis`](https://github.com/nanotech-empa/aiidalab-openbis)
- shared ELN widgets: [`aiidalab/aiidalab-widgets-base`](https://github.com/aiidalab/aiidalab-widgets-base)

## Durable Compatibility Decisions

- The openBIS app requires `aiidalab-eln>=0.1.4`; version 0.1.3 predates the
  required openBIS connector.
- `aiidalab-eln` 0.1.4 was released on 2026-05-22 and remains the latest release
  as of 2026-07-30.
- The widgets-base ELN implementation no longer needs a local
  `requests_cache.disabled()` workaround when used with a sufficiently recent
  AiiDAlab release.
- As of the July 2026 openBIS testing work, the compatibility target is
  ipywidgets 8. The earlier attempt to retain ipywidgets 7 behavior was
  superseded because the app will only be used from ipywidgets 8 onward.
  Simpler ipywidgets 8 constructs such as assigning `accordion.titles` are
  acceptable.
- The 2026-07-30 stale-action-icon fix in the register-preparation widgets was
  intentionally kept source-compatible with Python 3.9 and ipywidgets 7 APIs:
  it uses `Accordion.children`, `Accordion.set_title(...)`,
  `Accordion.selected_index = None`, and standard widget observers. This was
  verified by code/API inspection rather than by running a Python 3.9 /
  ipywidgets 7 environment. The broader app compatibility target above remains
  ipywidgets 8 unless maintainers decide otherwise.
- **Superseded on 2026-09-17:** the schema-aligned simulation stack's temporary
  Python 3.9 compatibility window is closed by integration PR #128. The
  integrated application now declares Python >=3.12 and `aiida-core>=2.8,<3`;
  unsupported older runtimes are no longer a validation target.
- The simulation exchange contract is the new eleven-type schema only. There is no
  requirement to import or export legacy `PDOS`, `STM_SIMULATION`,
  `GEOMETRY_OPTIMIZATION`, or `SPM` objects. `DOS` carries the PDOS distinction,
  UK-spelled `GEOMETRY_OPTIMISATION` is canonical, and `SPM_SIMULATION` covers
  simulated-probe-microscopy results without conflating them with experiments.
- **September 26 support-policy update:** modern work targets Python >=3.12,
  AiiDA >=2.9.2 and AiiDAlab >=26.9.0. The previous >=2.8 package declaration
  remains a dated implementation fact, not the new policy. Source release
  `v0.1.0` separately preserves the Python 3.9/AiiDA 2.6 production line.
  AQE 4/AQE 5 archive/result exchange remains required even though new QE
  calculations target AQE 5.
- Importing an AiiDA-backed simulation restores the archive and its connected
  provenance graph. It does not install missing AiiDA plugins, apps, viewers,
  executables, or authentication; those remain the AiiDAlab user's
  responsibility. An `UNCLASSIFIED_SIMULATION` is importable when it links an
  `AIIDA_NODE`; any simulation without that link is data-only and exposes its
  non-preview datasets for download instead.

## Implemented Work

[`aiidalab-widgets-base#751`](https://github.com/aiidalab/aiidalab-widgets-base/pull/751)
was merged. It removes the requests-cache workaround and dependency and was
validated together with openBIS in the real AiiDAlab instance.

[`aiidalab-eln#89`](https://github.com/aiidalab/aiidalab-eln/pull/89) was merged
on 2026-05-26. It fixes the configure-ELN widget connection message. Its CI
debugging on 2026-05-23 is also durable context: the original failing check was
not a hook failure but `pre-commit/action@v2.0.0` failing at GitHub cache lookup
with `getCacheEntry failed: Our services aren't available right now`. Commit
[`155c13f`](https://github.com/aiidalab/aiidalab-eln/commit/155c13f03da47ef7cb8cde6ca6ebe32fb5820646)
replaced that old action with `actions/checkout@v4`, `actions/setup-python@v5`,
`python -m pip install pre-commit`, and `pre-commit run --all-files`. Once that
transient/cache failure was removed, CI exposed a real merge-result flake8
failure: `F821 undefined name 'PCA'` in `aiidalab_eln/openbis/__init__.py`.
The PR branch had to merge current `main`, whose `#88` had removed the
`sklearn` import, and commit
[`96dabec`](https://github.com/aiidalab/aiidalab-eln/commit/96dabec52af8b244b223e5ce53a0c43194a33d83)
restored `from sklearn.decomposition import PCA`. GitHub Actions run #332 for
commit `96dabec` completed successfully.

[`aiidalab-openbis#114`](https://github.com/nanotech-empa/aiidalab-openbis/pull/114)
remains open. On 2026-07-30 it was verified with head branch
`fix-package-discovery-py312` at commit
[`2b91a2c`](https://github.com/nanotech-empa/aiidalab-openbis/commit/2b91a2c84c6b773df98445ec30a6eefa371b5b2a)
(`Harden accordion title updates`). Its accumulated fixes include:

- Correct setuptools discovery with `packages = find:` so `aiida_openbis` is
  importable after editable installation.
- Require `aiidalab-eln>=0.1.4`.
- Create `logs/` before writing `logs/upload_logs.pid`.
- Use a relative import for the sibling `custom_widgets` module.
- Assign accordion children before titles and guard title updates during widget
  state loading, avoiding ipywidgets 8 `IndexError` failures.
- Additional guards for preparation actions, observables, stale icons, and
  dropdown/title updates discovered during later ipywidgets 8 testing.
- Initialize experiment/sample-selection dropdowns explicitly with the sentinel
  value `"-1"` when the placeholder row should be shown. ipywidgets 7 selected
  that option implicitly in some cases, but ipywidgets 8.1.8 did not.
- Replace stale title-clearing loops with direct `children = []` and
  `titles = ()` resets, and rebuild accordion titles from remaining widgets
  after removal.
- Fabio Lopes reported a specific stale-title reproduction in the
  register-preparation tab: add a process step, select/create an instrument,
  add an action such as annealing so the process-step title is populated, remove
  the process step, then add a new process step. The new step must not inherit
  the removed title. The durable fix is the same PR #114 title hardening:
  clear old accordion titles before replacing children, then rebuild titles
  from the remaining or newly added widgets.
- A later register-preparation action-icon repro was verified by the AI user as
  working after the stale icon prefix was made a derived state: process-step
  icon brackets are recomputed from the live action widgets when an action type
  changes or an action is removed, and empty accordions clear their selected
  index. PR #114 head was re-verified on 2026-07-30 as
  [`2b91a2c`](https://github.com/nanotech-empa/aiidalab-openbis/commit/2b91a2c84c6b773df98445ec30a6eefa371b5b2a).

The companion documentation branch `add-openbis-simulation-objects` contains
commit
[`c9e6765`](https://github.com/nanotech-empa/aiidalab-openbis/commit/c9e6765)
(`Add openBIS simulation object type draft`), which started the
`docs/simulation_object_types.md` specification. **Superseded on 2026-09-03:**
the schema document, provisioning code, and implementation are now integrated
and extended in `aiidalab-openbis#120`; use that PR rather than the standalone
draft branch for current review.

### Schema-aligned simulation exchange

Draft [`aiidalab-openbis#120`](https://github.com/nanotech-empa/aiidalab-openbis/pull/120)
targets `master` from `feature/aiidalabexports`. On 2026-09-12 it was open,
draft, mergeable, and at commit
[`64a2dd7`](https://github.com/nanotech-empa/aiidalab-openbis/commit/64a2dd7a318b88ec8d7ada8edeebbdd83cdc09e1)
(`Use a dedicated Executables collection`). Fabio Lopes's detailed
[review](https://github.com/nanotech-empa/aiidalab-openbis/pull/120#pullrequestreview-5103253765)
was treated as authoritative pyBIS guidance: all review comments were addressed
or answered, and he was thanked and asked to test/comment again. Startup
slowness remains deliberately separated into a later performance PR.

The current schema contract is exactly these eleven simulation types:

- `ENERGY_CALCULATION`
- `GEOMETRY_OPTIMISATION`
- `BAND_STRUCTURE`
- `BAND_UNFOLDING`
- `CHARGE_ANALYSIS`
- `DOS`
- `MINIMUM_ENERGY_PATH`
- `SPM_SIMULATION`
- `VIBRATIONAL_SPECTROSCOPY`
- `MOLECULAR_DYNAMICS`
- `UNCLASSIFIED_SIMULATION`

The earlier generic `REACTION_BARRIER` proposal is superseded by
`MINIMUM_ENERGY_PATH`. MEP records distinguish NEB, CI-NEB, replica-chain, and
specified `OTHER` methods and store endpoint structures, path energies,
forward/reverse barriers, collective variables, and constraints where
applicable.

The provisioner reuses compatible property and object types, refuses unsafe
replacement when existing instances would be affected, and changes only
explicitly approved definitions. During development the AI user approved
correcting `CHARGE` to a floating-point property and `AIIDA_NODE` to the new
schema definition. Existing unrelated property types and
`ELN_SETTINGS`/`GENERAL_ELN_SETTINGS` content must not be modified. All ten new
simulation types have `SHOW = true` and `SHOW_ON_NAV = true`; no other object
types were changed for that menu task.

The export preflight resolves AiiDA provenance against shared openBIS `CODE`,
`COMPUTER`, and `EXECUTABLE` records before creating simulation results:

- A normalized openBIS code name must occur in the AiiDA Code label.
- A computer can match the AiiDA Computer label or, as a fallback, its
  description. This supports descriptive local records without modifying AiiDA
  provenance.
- An executable is preferentially identified by the AiiDA Code UUID, then by
  its linked code, computer, executable path, plugin entry point, and label.
- A unique match is reused without prompting. A missing or ambiguous match is
  shown to the user, who can select an existing object or explicitly create the
  missing record. Export never silently duplicates a matched provenance object.

The authoritative collection boundaries are:

- open-source software:
  `/LAB205_SOFTWARE/COMPUTATIONAL_SIMULATIONS/OPEN_SOURCE_SOFTWARE_COLLECTION`
- custom software:
  `/LAB205_SOFTWARE/COMPUTATIONAL_SIMULATIONS/CUSTOM_CODE_COLLECTION`
- proprietary software:
  `/LAB205_SOFTWARE/COMPUTATIONAL_SIMULATIONS/PROPRIETARY_SOFTWARE_COLLECTION`
- executables:
  `/LAB205_SOFTWARE/COMPUTATIONAL_SIMULATIONS/EXECUTABLE_COLLECTION`
- local computers:
  `/LAB205_EQUIPMENT/COMPUTING_EQUIPMENT/COMPUTING_EQUIPMENT_LOCAL_IT_HARDWARE`
- external/HPC computers:
  `/LAB205_EQUIPMENT/COMPUTING_EQUIPMENT/COMPUTING_EQUIPMENT_EXTERNAL_AND_HPC_RESOURCES`

Export never moves an existing computer between collections. A one-time,
explicitly reviewed development migration moved the existing MacBook and Daint
records to the correct equipment collections while preserving their permIDs.
The development instance contains reusable records for CP2K, Quantum ESPRESSO,
LAMMPS, ORCA, Gaussian, cubehandler, and stm; Daint/ALPS at CSCS; and MacBook
Pro 7723 at Empa. These are shared provenance records and must survive repeated
test cleanup.

Duplicate detection is authoritative in openBIS, not in the local AiiDA
database. The result identity is scoped to an openBIS space and consists of the
simulation object type plus `AIIDA_SOURCE_UUID`, where the UUID belongs to the
concrete result-producing WorkChain. The object type already expresses the
result role, so the proposed `AIIDA_RESULT_ROLE` property was rejected as
redundant. This prevents a copied/imported AiiDA database from re-exporting
someone else's result unnoticed, while allowing an intentional independent copy
in another space. A structured `openbis_exports` AiiDA extra caches links for
convenience, but the server-side query remains the source of truth. Compound
exports reuse components already present in the target space and create only
missing components; exporting SPM can therefore reuse an existing geometry and
charge-analysis component and create only the SPM component.

**Superseded by the single-root contract on 2026-09-16:** the earlier design
assigned one archive-backed `AIIDA_NODE` per provenance block. `WFMS_UUID` retained
the principal root, while structured `AIIDA_ROOT_UUIDS`
recorded every root process included in the archive. Multiple scientific result
objects from one top-level workflow may point to the same `AIIDA_NODE`; a
preceding independent block such as geometry optimisation keeps its own minimal
archive. The established connected-node traversal is preserved to minimize
overlap without reducing an AiiDA action block to one isolated node.

Each exported component links its archive-backed `AIIDA_NODE`, scientific
parent/child atomistic models, and resolved executables. pyBIS-specific boundary
rules discovered during implementation are durable:

- The experiment dropdown returns a collection permID. Passing it directly as
  the new object's `space` produced PostgreSQL `column t0.perm_id does not
  exist`; resolve the collection's project space code before object creation.
- pyBIS can treat arbitrary attribute assignment as a server property. The
  client-only `_aiidalab_created` marker therefore uses
  `object.__setattr__`, with a regression test.
- Relationship/property values are normalized because pyBIS may return an
  object, mapping, string, or sequence depending on the API path.
- Direct property access, direct permID lookup, server-side `where` filters,
  and parent links during creation are preferred over compatibility wrappers
  and whole-inventory scans.
- Schema-specific REAL properties replaced the earlier raw-dictionary/JSON
  quantity workaround that triggered `HashMap cannot be cast to String`.

Every generated ELN preview is presented as a suggestion before export and can
be replaced by drag-and-drop for the main result and predecessor components.
A constant STM array produces an honest no-spatial-contrast preview instead of
a misleading colour map. The upload boundary accepts both the ipywidgets 7
mapping representation and the ipywidgets 8 tuple/list representation while
the then-active temporary Python 3.9/3.12 compatibility window was being
maintained. That window was later closed by PR #128, as recorded below.

The import UI discovers all eleven schema types, including archive-backed
`UNCLASSIFIED_SIMULATION`. Selected results are grouped by unique `AIIDA_NODE`,
so a shared archive is imported once. AiiDA then deduplicates by UUID and
restores the connected provenance graph; it is acceptable for an SPM archive
to include its geometry and connected calculations. Import does not install
missing plugins, apps, viewers, codes, or credentials. A simulation without an
`AIIDA_NODE` is data-only and exposes non-preview datasets for browser download,
including original tar archives when present.

The notebook/app integration now anchors log and uploader paths to the actual
app root and starts the uploader with that `cwd`. A relative `logs` path once
created an empty `/home/jovyan/apps/logs`; because AiiDAlab treats every
top-level directory in its app root as an app, the homepage failed with
`Did not find logo in logs metadata`. The exact empty directory was removed and
all runtime paths were corrected. The simulation notebook also uses the same
front-end no-scroll hook as `aiidalab-home`, and export refuses `None`, an empty
value, or the `-1` placeholder experiment before any openBIS preparation.

### Shared openBIS structure importer and origin round trip

The structure-import path is implemented once in
[`aiidalab-eln#93`](https://github.com/aiidalab/aiidalab-eln/pull/93), commit
[`69a3d7d`](https://github.com/aiidalab/aiidalab-eln/commit/69a3d7d6cdaa3c402ea1db0a7b9e53b52018c89d),
rather than copied into individual applications. It searches openBIS
`ATOMISTIC_MODEL` records by dimensionality, contained elements, maximum atom
count, name, and formula, and searches `MOLECULE` concepts by number, name, or
formula. The openBIS connection is lazy and is made only when Search is
pressed.

For an AiiDA-backed atomistic model, the importer first reuses the exact local
`StructureData` UUID when present. Otherwise it inspects the directly linked
AiiDA archive read-only, creates a temporary thin archive containing only the
requested `StructureData`, imports it with its UUID preserved, and lets AiiDA
deduplicate it. A manually uploaded openBIS model without an AiiDA UUID creates
its first `StructureData` from a supported raw geometry. The resulting standard
`eln` extra records the openBIS instance, object permID, object type,
representation, dataset/file, and exact structure fingerprint.

Molecular concepts expose only representations that actually exist: a stored
geometry, planar CDXML, or a three-dimensional geometry generated from SMILES.
The importer does not infer CDXML from an ELN preview image. On 2026-09-12 the
development instance verified this distinction: concept 305 contains only a
SMILES property and `molecule_305.png`, whereas concept 727 (`3HTPZnP`,
`C72H52N4Zn`) has raw `727a.cdxml`; the user confirmed that the latter exposes
and successfully loads both CDXML and SMILES options.

### Periodic CDXML reconstruction and structural search prototypes (2026-09-23; superseded)

Two notebook prototypes were built locally to explore a future structure-upload
workflow. At that date they were not in a Git repository or part of the openBIS
app/shared importer. Their prototype-only status was superseded on 2026-09-25
when the reviewed implementation was integrated into draft PR #133; the dated
algorithm and inventory evidence below still explain that implementation.

The reconstruction prototype accepts an AiiDA structure identifier and is
currently limited to planar, one-dimensionally bonded C/H systems. It derives a
conservative periodic heavy-atom graph with ASE covalent radii, counts explicit
hydrogens, and solves a deterministic single/double-bond assignment as a mixed
integer valence problem. C-C reference lengths of 1.47 and 1.34 angstrom rank
valid single/double alternatives. They do not define connectivity. Plausible
longer C-C edges up to 2.25 angstrom are suggested only when both endpoints
have spare coordination; mutually unique candidates may be inferred
automatically, while all candidates remain visible for review.

The notebook editor shows three cells with inward-facing square brackets. A
user can select two carbons to add or remove a bond, accept or reject pending
long-bond suggestions, and set or clear a radical electron on a carbon. Every
edit reruns the valence solver and export is enabled only for a valid result.
The layout optimizer targets equal bond lengths and regular-polygon angles for
bounded rings while retaining the periodic quotient graph and a weak anchor to
the projected ASE geometry. Export writes only heavy-atom nodes, records the
hydrogen counts for implicit interpretation, and writes the central repeat unit
plus its crossing bonds as a CDXML bracketed group. The user visually verified
the final structure in both the existing importer and ChemDraw after the bracket
orientation and a missed long bond were corrected.

The companion structural-search notebook is read-only and currently reports
module version 0.5.0. It refuses an openBIS hostname without dev, reads
MOLECULE SMILES properties plus CDXML files from attachment/raw datasets, and
caches derived descriptors and openBIS identifiers without credentials or raw
authenticated requests. Its 2026-09-23 dev snapshot contains 915 molecule
objects: 703 valid SMILES representations, 365 ordinary CDXML representations,
three periodic CDXML representations, 368 parsed CDXML files, four CDXML parse
failures, and 707 objects with at least one searchable representation. Nine
objects have at least one recorded representation error. This is a dated dev
snapshot, not a production inventory.

Finite structures use RDKit canonical isomeric SMILES for strict identity and
standardized fragment-parent, uncharged, canonical-tautomer SMILES for
equivalence. Periodic structures are converted to a quotient graph whose exact
key combines canonical three-cell and five-cell cyclic covers, making the key
independent of atom IDs, coordinates, bracket direction, and displayed-cell
count for the supported cases. Periodic-to-finite comparison is disabled by
default and available only as an exploratory option. Results distinguish exact,
equivalent, containment, and Morgan-radius-2/Tanimoto similarity; only exact
establishes a duplicate. After visual review showed that lower scores were not
useful, the user-facing quality slider was remapped so 0 means Tanimoto 0.75 and
100 means 1.00.

Two UI failures shaped the final prototype. RDKit normalization emitted a large
red log stream during index construction; bulk parsing now blocks RDKit logs
and retains concise per-record errors instead. The original query preview drew
the internal periodic cyclic cover and also failed when RDKit returned an
IPython image lacking a Pillow-style save method. Image conversion now accepts
bytes, IPython image data, or Pillow images, and the query preview renders the
actual CDXML coordinates, bonds, radicals, and inward-facing brackets.

### Versioned molecular search, creation flow and target schema (2026-09-24–25)

Draft
[`aiidalab-openbis#133`](https://github.com/nanotech-empa/aiidalab-openbis/pull/133)
versions the structural-search and reviewed creation workflow on branch
`feature/product-cxsmiles`, stacked on startup PR #132. Its September 25 verified and
installed head was
[`ded3d24`](https://github.com/nanotech-empa/aiidalab-openbis/commit/ded3d242f8d07b6b7d2a12f07de0fc0e625b02f0).
The search implementation began in
[`3e94b07`](https://github.com/nanotech-empa/aiidalab-openbis/commit/3e94b07),
the reviewed periodic generator was integrated in
[`a35bb43`](https://github.com/nanotech-empa/aiidalab-openbis/commit/a35bb43),
and the complete search/create/attach/reindex/select flow was added in
[`f710f52`](https://github.com/nanotech-empa/aiidalab-openbis/commit/f710f52).
The UI accepts either SMILES text or a CDXML file, searches every available
CDXML attachment plus stored SMILES, and exposes exact identity, normalized
equivalence, substructure and Morgan/Tanimoto similarity. Exact identity is the
duplicate criterion; a similarity result alone does not establish that an
object already exists. The user-facing similarity scale maps 0 to Tanimoto
0.75 and 100 to 1.00 because lower scores were experimentally unhelpful.

The normative molecular model is a decision captured in
`docs/openBIS_schema_documentation.md`, not a transcription of the current
development server. `dev205` may contain obsolete types or omit newly approved
fields; those differences define deployment/migration work and must not be
copied back into the target document. This rule resolved
[`aiidalab-openbis#130`](https://github.com/nanotech-empa/aiidalab-openbis/issues/130)
as follows:

- One openBIS `MOLECULE` object type represents both finite precursor molecules
  and periodic product molecules. They are separated by the existing
  `PRECURSOR_COLLECTION` and the new `PRODUCT_COLLECTION`, not by object type.
- Finite molecules use `SMILES`. Periodic repeat structures use `CXSMILES` when
  available. CDXML remains the editable ChemDraw representation in both cases.
- `MOLECULE` accepts zero or more `MOLECULE` parents, as Fabio requested. The
  relation is optional and multivalued.
- There is no distinct target `REACTION_PRODUCT_CONCEPT` or
  `MOLECULE_CONCEPT` type. Compatibility names in Python/configuration resolve
  to `MOLECULE`; the reaction-product link points to a product `MOLECULE`.
- `ATOMISTIC_MODEL` remains a separate geometry/provenance object. The schema
  change does not replace or rewrite atomistic models; its single molecule
  relationship can point to concepts from either molecule collection.

The target schema document also records the approved eleven simulation object
types, their property assignments, vocabularies, metadata and relationships.
The schema classes, LinkML YAML, AI-agent lookup tools and collection
configuration were aligned with that document in `e568d85`. Commit `c28f6af`
removed retired simulation definitions from the normative document; the old
deployed state was consulted only to identify migration gaps. The product
collection was empty during the dev audit and the planned first end-to-end
population test is
a GNR product after the workflow is ready.

The 2026-09-24 statement that PR #133 lacked geometry-to-CDXML reconstruction
and creation is superseded. After an AiiDA workflow is checked, precursor and
product selectors can open the integrated editor for planar C/H structures
with exactly one bonded periodic direction. The user reviews inferred bonds,
long-bond candidates and radicals; export remains disabled until carbon valence
is valid. The generated CDXML/PNG remain in notebook memory, and the reviewed
CDXML becomes the active collection-scoped search query without emulating a
browser upload.

An exact or normalized-equivalent match blocks duplicate creation. Otherwise
the user can create a `MOLECULE` in the selector's configured collection. The
app refreshes the live collection immediately before writing, validates and
stores `SMILES` or periodic `CXSMILES`, attaches the reviewed CDXML as
`ATTACHMENT` and PNG as `ELN_PREVIEW`, reindexes the object, verifies an exact
match and selects it for the simulation. The optional `CXSMILES` assignment was
added and verified additively on dev205. This flow does not change
`ATOMISTIC_MODEL` objects or their existing concept relationship semantics.

A live dev205 end-to-end test created a periodic `C12H2` 6ZGNR in
`PRECURSOR_COLLECTION` because the precursor **Add molecule** control was used,
stored matching CXSMILES/CDXML/PNG, reindexed it as exact and selected it. That
test record was then deleted to permit a clean repeat; it was not the still-open
first product-collection population test. The stored PNG was a valid
`667 × 1434` image. A separate UI error stretched previews: commit
[`ded3d24`](https://github.com/nanotech-empa/aiidalab-openbis/commit/ded3d242f8d07b6b7d2a12f07de0fc0e625b02f0)
now computes both displayed dimensions with
`min(1, 300 / max(width, height))`, sets both native image traits and layout
sizes, and never upscales smaller images.

Each AiiDAlab instance keeps a collection/server-specific local index, while
openBIS remains authoritative. Commit
[`21b2cca`](https://github.com/nanotech-empa/aiidalab-openbis/commit/21b2cca3a8e5eb39dfcb1479986ab9382b8d39c3)
checks a lightweight live manifest before every search. An unchanged manifest
reuses the cache, deletions are pruned, and new objects, structural-property
changes or CDXML dataset changes rebuild the index before matching. Therefore
one collaborator sees molecules created by another on the next **Search**;
existing displayed results do not update in the background. **Update index**
remains an explicit force-rebuild control. The create path still performs a
full pre-write refresh. A truly simultaneous creation of the same structure can
still race without a server-side uniqueness constraint, lock or idempotency key.

Validation at the final draft series included 291 tests in the full suite
(excluding the pre-existing watchdog collection problem), 83 focused search and
simulation-widget tests against the installed app, fatal Ruff checks and clean
AiiDAlab app-root audits. Independent ChemAxon/ChemDraw CXSMILES and
bracketed-CDXML round trips are still required before production rollout.

[`aiidalab-widgets-base#820`](https://github.com/aiidalab/aiidalab-widgets-base/pull/820),
commit
[`c40ae9d`](https://github.com/cpignedoli/aiidalab-widgets-base/commit/c40ae9d17584c41bf0c2dfc450949f11bc5abffb),
preserves the `eln` origin through `StructureManagerWidget` edits without
altering the input node. Stacked
[`aiidalab-openbis#123`](https://github.com/nanotech-empa/aiidalab-openbis/pull/123),
commit
[`b4d7914`](https://github.com/nanotech-empa/aiidalab-openbis/commit/b4d791484b65896e6a81b073af27397f22ecaf74),
uses that origin during export: an unchanged manual atomistic model is reused
and receives its first AiiDA UUID only when the server field is empty; edited
geometry creates a new model; conflicting existing UUIDs are never overwritten;
and molecular-concept ancestry is linked automatically.

On 2026-09-13, the importer PR #93 advanced to
[`01e977a`](https://github.com/aiidalab/aiidalab-eln/commit/01e977a67035dd39741b73e3458a919ddfe884fd).
It records explicit openBIS parent/child relationships in JSON-safe structure
extras even when the requested StructureData already exists locally. The
`eln` extra holds the latest selected origin and `eln_origins` preserves
distinct earlier origins. This addresses the reuse path without adding inputs
to QE or other workflows: the user explicitly requires this integration to
operate through structure extras.

Export PR #123 advanced to
[`6b31f30`](https://github.com/nanotech-empa/aiidalab-openbis/commit/6b31f30a83e7b845b8d309068b1761712839a7be).
It resolves explicit molecular-concept parents from these extras or from the
exact UUID-matched openBIS model and shows them in the molecule selectors.
An atomistic model may legitimately have no molecular-concept parent; its
simulation provenance remains valid. No concept is inferred from CH4 or other
chemical formulas alone.

The application integrations are
[`aiidalab-empa-surfaces#318`](https://github.com/nanotech-empa/aiidalab-empa-surfaces/pull/318)
at `f8f53d1` and
[`aiidalab-empa-nanoribbons#87`](https://github.com/nanotech-empa/aiidalab-empa-nanoribbons/pull/87)
at `6212b0b`. `aiidalab-eln` is intentionally optional in both applications:
if it is not installed, submission notebooks still start and simply omit the
From openBIS importer. Both applications target Python 3.12 and pin the
provenance-preserving widgets-base commit. Canonical notebooks alone are
versioned; repository ignore rules protect numbered Jupyter/Appmode copies.

### Shared CDXML renderer and recovered component stack (2026-10-09)

This dated update supersedes earlier installed-head statements for structural
search, while retaining their dev205 inventory and creation evidence.
[nanotech-empa/aiidalab-openbis#133](https://github.com/nanotech-empa/aiidalab-openbis/pull/133)
remains open draft, stacked on #132, at installed/tested source
8d9e542b418be3f240bea6eabe8429ae51cb4d07. It was briefly marked ready during
the premature-merge episode, then restored to draft; no openBIS PR was merged.
The #128 -> #132 -> #133 canonical series remains intact.

Surface and openBIS share aiidalab_widgets_empa.cdxml_rendering:
render_cdxml_png renders original CDXML coordinates/topology, labels, charges,
radicals, ring double bonds and inward square brackets, while set_png_widget
preserves aspect ratio with a 300-pixel longest-side cap. Manual double-bond
position overrides are respected; unspecified ring doubles are drawn inward.
The renderer uses a local Figure/Agg rather than process-global pyplot.

The API first appeared in EMPA widget commit
c5aae9a6b62e0eb9233af230d737184b2d628be9. The current exact dependency is
fa1c9429f886d20bfe1a37d3ef75ba6d21042ee2 from
[nanotech-empa/aiidalab-widgets-empa#10](https://github.com/nanotech-empa/aiidalab-widgets-empa/pull/10),
which retains the importer/renderer merged in #9 and explicitly declares the
user-approved Python >=3.12/AiiDA >=2.8 component target. Published widget
0.2.2 lacks these features; simply requiring >=0.2.2 is insufficient.
The Surface editor consumer is now
[nanotech-empa/aiidalab-empa-surfaces#327](https://github.com/nanotech-empa/aiidalab-empa-surfaces/pull/327);
premature #324 was reverted by #325. See the
[platform topic](aiida-aiidalab-platform.md#cdxml-importer-editor-and-pr-recovery-2026-10-09)
for the recovered source/alpha topology and scientific importer constraints.

openBIS generation, query previews, exports and molecule-image sizing use
the shared implementation. Generated and uploaded CDXML queries preview before
search. Review-only bond suggestions are orange/dashed and excluded from ring
inference; the final PNG is rendered from the exact exported/attached CDXML
bytes without pending overlays. Switching to SMILES or an invalid upload
clears the CDXML preview. Existing stored PNG datasets are not rewritten.

Validation of the shared-renderer implementation passed 313 tests excluding
the pre-existing watchdog collection failure, and 98 focused generation/
creation/search/simulation-widget tests in the installed app. Coverage includes
exported-PNG/CDXML agreement, query switching/malformed uploads, review overlays
and both aspect-ratio examples (600x400 -> 300x200; 300x900 -> 100x300).
The later fa1c942 dependency refresh changed widget metadata/CI rather than
the renderer API; imports, installed constraints and pip check were verified.
This session made no live openBIS object/schema changes and does not supersede
the outstanding production CXSMILES/ChemDraw round-trip and first product-
collection GNR test. The future Git-distributed descriptor cache remains a
proposal, with a live openBIS authority check required for correctness.

### Null-parent export regression and UI selection order

The initial origin-preservation commit `b4d7914` introduced a regression by
passing `parents=None` when creating a new atomistic model without an inferred
molecular parent. Previously the argument was omitted, so exports without
parents worked. pyBIS interpreted `None` as a relationship target and raised
`'NoneType' object has no attribute '_permId'`. Commit
[`b093bb2`](https://github.com/nanotech-empa/aiidalab-openbis/commit/b093bb2d8a6f82eb3b13ecd8cd3c19ed6f3e8090)
restores the omitted argument when the parent list is empty.

A molecule selected manually in the export UI did not prevent that crash:
the existing widget code applies selected concepts after `export_workchain`
returns, to the first upstream atomistic model only when it has no parents.
The failure happened earlier, while creating the optimized output model.
Thus the absence of a parent in structure extras did not imply the user had
left the UI selection empty. The fix lets the existing post-export link step
run; it does not change relationship policy or modify existing AiiDA workflows.

Validation on 2026-09-13: 81 tests passed in `tests/test_aiida_utils.py`, including
omission of the empty parent argument, and 59 in
`tests/test_simulations_widgets.py`, including a mocked export-callback test
that checks the selected molecule permID is passed to the model update.
The user subsequently reported the live export appeared to work. This is
user-reported smoke-test evidence, not a separate server-side graph audit.
PR #93 CI passed; PR #123 had no reported GitHub checks. Both branches were
clean and matched their remote heads at session close.

### Recoverable simulation export (2026-09-13)

Draft [PR #124](https://github.com/nanotech-empa/aiidalab-openbis/pull/124),
head `ef034fed4092f0eebdd087d3bcf92c955970248f`, is stacked on
`feature/openbis-structure-origin` (#123). Finding an existing simulation
object is no longer enough to declare export complete. The implementation
reconstructs completion from server objects, relationships, and dataset file
inventories, including after a notebook restart, and presents a persistent
complete/incomplete report with explicit retry.

Retry reuses published results and uploads only missing components: shared
archives, structure data/previews, result links/previews, and charge-analysis
attachments including the three Bader files. After upload failure it rechecks
server state. An unreadable inventory stays unverified rather than becoming
permission to upload duplicates. Recovery is not a distributed transaction
or a multi-kernel lock, and file inventories do not establish byte-level
archive integrity. Manual/unclassified uploads were outside #124 and are now
covered by #126 below; production experimental workflows remain outside it.

Valid existing `.aiida` archives are preserved even when local structure
extras acquire newer openBIS annotations. Extras are mutable local metadata,
not a reason to replace an archive or a scientific node. Local metadata-update
failures are distinguished from remote publication failures. Recovery also
fixes double encoding of newly generated ASE JSON. Main-root archive
boundaries and historical AiiDA-node support remain unchanged.
The existing null-parent failure section above records the earlier regression,
not a requirement for every model to have a molecular parent. Suggested
concept links are editable; the user's selections are authoritative.

Validation: 174 focused tests passed on Python 3.12, covering recovery,
integration, widgets, AiiDA utilities, and simulation widgets. Nine recovery
contract tests and runtime syntax checks passed on Python 3.9. All nine
changed Python files passed formatting; the five new files passed Ruff, with
nine inherited findings unchanged in older files. The user confirmed the
normal molecular-concept-to-CP2K-to-openBIS round trip, with geometry
optimization and charge analysis. No real-server interruption was deliberately
injected. At that validation point the openBIS app still carried a Python 3.9
exception with retirement planned for 2027. PR #128 subsequently closed that
exception; this historical result is not a current compatibility claim.

The implementation contract is in `docs/simulation_object_types.md` in the
openBIS app. The companion object-specification repository
`aiidalab-openbis-simulation-doc`, branch `add-openbis-simulation-objects`,
was clean and synchronized at
`384589b0f5fcc5df3c60a152c22dad6e24c04ada`.
The tested export-recovery source and object documentation were committed
and pushed before closing the session.


### Single-root archives and session handoff (2026-09-16)

[Draft PR #126](https://github.com/nanotech-empa/aiidalab-openbis/pull/126)
is committed and pushed at
`961d124528eeed4d83b1918f615302e9ce5f80cb`, branch
`feature/single-root-aiida-archives`. The deployed openBIS checkout is clean
and matches this head. The verified open stack is #120 -> #123 -> #124 ->
#125 -> #126; each targets the preceding feature branch, not master.
[PR #125](https://github.com/nanotech-empa/aiidalab-openbis/pull/125),
`700e7df436e6d3be9f33b39ba53baae64edf5e0b`, fixes molecule suggestions after
legacy preprocessing: inspect the actual workflow input first, then follow
only standalone calcfunctions with one distinct StructureData input through
typed INPUT_CALC links. Stop at ambiguous inputs, CalcJobs, workflows or cycles.
No workflow signature or scientific node is changed. The user reported a
successful nanoribbon export afterward; this is not a complete graph audit.

**Current contract, superseding the multivalue-root design:**

- `WFMS_UUID` is scalar. One `AIIDA_NODE` represents one main process and one
  matching archive. `AIIDA_ROOT_UUIDS` is retired, not replaced by CSV, JSON,
  newline-delimited text or a multivalued `WFMS_UUID`.
- A manual archive with N main roots becomes N `UNCLASSIFIED_SIMULATION`
  objects, N `AIIDA_NODE` objects and N regenerated single-root archives.
  Roots are ProcessNodes with no incoming CALL_CALC/CALL_WORK link **inside
  the supplied archive**. Zero roots cannot form a simulation archive.
- First Save inspects/prepares N independently editable schema-driven cards
  initialized from common parameters, with per-root name/UUID. The user
  reviews and confirms them; every card is validated before any remote write.
  Multiple roots require the Unclassified Simulation type.
- Split directly from the read-only archive backend: preserve UUIDs, call
  trees, input/output data and repository files, without importing into the
  user's database or following creators/callers backward into unrelated roots.
  Shared data may occur in several archives with the same UUID.
- Only derived archives are uploaded; the original is not an extra attachment.
  The user's original local file is untouched. Previews, other attachments,
  executables and selected parents are shared; result properties are editable
  per card.
- Manual result identity is object type + root AIIDA_SOURCE_UUID + target
  space. Reuse saved objects/properties and resume missing files; unknown
  remote inventories block speculative writes. Lost create/upload responses
  must not cause duplicates.
- Automatic classified results still share one archive per main workflow;
  AIIDA_SOURCE_UUID identifies the actual result-producing process and need
  not equal the root. ATOMISTIC_MODEL.WFMS_UUID identifies a structure.
- Simulation import validates that the actual single root matches WFMS_UUID
  before invoking AiiDA import. There is deliberately no legacy multiroot
  simulation compatibility layer; experiment functionality remains production
  and outside this redesign.

Implementation ownership: `src/aiida_archives.py` handles archive inspection,
root validation and extraction; `src/manual_simulations.py` handles publication
and recovery; `simulations_widgets.py` provides review/import integration.
`aiida_utils.py`, `simulation_schema.py` and both schema/usage documents were
updated together. Shared importer #93 already uses scalar structure UUIDs and
needs no companion change. Its installed editable source is
`/home/jovyan/worktrees/aiidalab-eln-openbis-importer`, at `01e977a`, not the
separate checkout under `apps/aiidalab-eln`.

Validation: **215 tests passed** on Python 3.12.11/AiiDA 2.8.0/pyBIS
6.9.1.0rc1. The selected files were `test_aiida_archives`,
`test_manual_simulations`, `test_simulations_widgets`, `test_aiida_utils`,
`test_export_recovery`, `test_export_recovery_integration`,
`test_export_recovery_widgets`, `test_molecule_lookup` and
`test_process_steps_template_order`. Real isolated AiiDA fixtures exercise
three roots, shared/chained data, nested calls, unchanged source/database,
root mismatch rejection and interrupted second-record publication. openBIS
responses are fakes in these tests, not live uploads. Changed-file pre-commit
and pre/post app-discovery audits passed. Python 3.9.23 syntax compilation
passed; full 3.9 runtime tests were **not** run because that interpreter lacks
AiiDA/pytest. Dependencies and the temporary compatibility exception are
unchanged. Exclude the historical `tests/test_watchdog.py` executable demo:
it connects to openBIS and uploads at module import.

**Dev schema retirement already completed:** on
`https://openbis-empa-dev205.ethz.ch`, backed up 25 AIIDA_NODE field values and
the complete definition/assignment; removed only the sole AIIDA_NODE assignment
and unused property definition for AIIDA_ROOT_UUIDS. Verified preservation of
all 3,207 objects, non-target properties/relations, 3,477 datasets, WFMS_UUID
and other schema assignments. No objects/datasets or AiiDA nodes were deleted.
Local audit artifacts are under
`/home/jovyan/reports/openbis-single-root-migration-2026-09-16/`:
`before.json`, `after.json`, `REPORT.md`, `migrate.py`.
These are recovery aids, not portable backups. **Do not rerun the completed
migration. Restart old app kernels before export**, because old code still
writes the removed field.

Next safe actions: restart the app, user-test a real multi-root upload through
review/confirmation/publication/reimport, then test normal automatic exports.
Keep #126 draft until that browser round trip is verified. No new app
prerelease was made for this change.

### Multivalue defect versus large-upload failure

The 2026-09-16 dev-server diagnostic reproduced a singleton multivalued
VARCHAR read/update mismatch: raw getSamples returns a scalar UUID, and
resubmitting it unchanged fails JSON parsing; a one-element list succeeds.
For two values, both read and write are lists. Ordinary pyBIS updates normalize
the singleton and succeeded. Tiny 141-byte and three-chunk 22 MiB uploads
succeeded for absent/single/two-value variants, and a downloaded singleton
attachment had the same SHA-256. Fabio reported GUI editing/upload problems;
no complete browser reproduction was performed by the agent.
The scalar-root design avoids this field altogether without waiting for a
server release. It does **not** prove the large-transfer failure fixed.

For workflow UUID `d8723417-64b3-48f4-a065-3041c5e688f7`, the user-initiated
retry on 2026-09-15 created a **local** 1,502,296,760-byte .aiida file with
about 11 GiB free **locally**, then failed with BrokenPipeError. The target
AIIDA_NODE `20260915081259711-8959` still had zero datasets. AS and DSS reads
continued working; sampled sockets were CLOSE_WAIT and file/I/O positions
stalled. This indicates peer-side closure but does not identify proxy/backend,
disk exhaustion, a changed server setting, or the reason. Chunk staging does
not carry the target object's UUID properties; do not equate its failure with
a later object-edit error. Ask admins to correlate AS/DSS/proxy logs for
**2026-09-15 07:29–07:34 UTC**, and diagnose a bounded new retry by upload phase.

Local diagnostic records:
`reports/openbis-upload-retry-2026-09-15.md` and
`reports/openbis-multivalue-repro-2026-09-16/REPORT.md` under /home/jovyan.
The three synthetic diagnostic objects `20260916083332783-8981`,
`20260916083335708-8983`, `20260916083338441-8985` and their six datasets
were retained at that diagnostic point; later authorized cleanup superseded
that inventory. The schema retirement removes the field, not records by itself.
Do not replay any old mutation or cleanup script.

### Live multi-root validation, upload diagnostics and integration (2026-09-16/17)

The browser test of manual multi-root publication succeeded. The supplied
archive, described by the user as two unclassified workflows, contained six
main roots under the archive-root rule. The review UI produced six independently
reviewed `UNCLASSIFIED_SIMULATION` records, six scalar-UUID `AIIDA_NODE` records
and six derived `.aiida` files after read-only provenance traversal. The user
verified the six remote archive files. This closes publication/UI coverage of
the #126 split contract; Fabio Lopes will perform reimport validation, which is
still open.

All planned automatic exports succeeded except initially the nanoribbon workflow
UUID `d8723417-64b3-48f4-a065-3041c5e688f7`. Fabio reported that manually
uploading the same archive through openBIS worked. Failed-attempt residue was
inventoried before cleanup; the only new residue was an empty `AIIDA_NODE`,
which was soft-deleted under trash receipt 526 without changing local AiiDA.

[Draft PR #127](https://github.com/nanotech-empa/aiidalab-openbis/pull/127),
commit
[`b55ad0e`](https://github.com/nanotech-empa/aiidalab-openbis/commit/b55ad0ef956489c8e782eea4e9d13b1284e9b4e6),
adds allowlisted diagnostics to every simulation export initiated by
`ExportSimulationsWidget`, covering automatic classified exports, manual/
unclassified split archives and their attachments. It does not automatically
cover separate measurement/structure uploaders or external scripts. The GUI
retains the normal recovery report and adds a downloadable JSON report; a
private per-attempt JSONL log records archive creation, remote inventory,
dataset preparation, chunk staging, registration and readback, with a
15-second heartbeat. It excludes tokens, authenticated URLs, headers, payloads,
response bodies, arbitrary filenames and exception messages. Local log
retention is not yet automated.

The pyBIS 6.9.1.0rc1 upload implementation still uses its hard-coded 10 MiB
chunks, ten queue workers, existing retry adapter, TLS settings and request
bodies. The diagnostic wrapper is per dataset and does not patch the shared
client or global module. Nevertheless, event locks and flushed log writes can
change thread scheduling, so diagnostics are not behavior-neutral and the
successful retry below is not evidence that the BrokenPipe root cause was
fixed.

After #127 was loaded, the formerly failing export succeeded. Its fresh archive
was 1,502,296,865 bytes. The report observed ten simultaneous requests,
125.234 seconds of chunk transfer, successful dataset registration and
readback, and no failed request; the full attempt staged 1,502,580,355 bytes in
151 HTTP-200 requests including small attachments and finished in 219.172
seconds. This proves a complete successful pyBIS path on that attempt, not why
earlier attempts failed. A controlled repeated comparison with and without
diagnostics remains the safe way to evaluate a timing effect.

PR #127 validation covered 232 focused tests plus changed-file pre-commit,
Python 3.12 runtime checks and pre/post AiiDAlab discovery audits. It preserves
the existing no-automatic-second-upload recovery rule. Browser download of the
JSON report was not separately automated.

[Draft integration PR #128](https://github.com/nanotech-empa/aiidalab-openbis/pull/128),
commit
[`59273f9`](https://github.com/nanotech-empa/aiidalab-openbis/commit/59273f98c39218d37861ee0da5f0469fc2d7c910),
merges current `master` (`33a92c0`), authoritative simulation/diagnostic head
`b55ad0e`, and package/widget head `2b91a2c`. The simulation exporter, archive,
recovery, schema and diagnostic files were verified byte-identical to #127.
The integration declares Python >=3.12 and `aiida-core>=2.8,<3`, retains
`aiidalab-eln>=0.1.4`, and closes the old Python 3.9 exception. It passed 236
focused tests, editable installation without dependency upgrades, `pip check`,
real startup imports, ipywidgets 8 accordion smoke tests, changed-file
pre-commit and app-discovery audits. As of 2026-09-17 it is open, draft, clean
and mergeable against `master`; GitHub reports no automated checks.

The mandatory BOOLEAN `CONVERGED` field currently accepts unchecked as an
explicit `false`; required does not mean true. Before production, replace that
ambiguous checkbox with a no-default Yes/No control: no selection blocks
export, while No remains valid and exportable. This is intentionally deferred
from #128 because the open PR stack is already broad.

### Export workflow and startup performance (2026-09-23)

[Draft PR #128](https://github.com/nanotech-empa/aiidalab-openbis/pull/128)
has advanced to commit
[`c93929e`](https://github.com/nanotech-empa/aiidalab-openbis/commit/c93929e6649be99b304bca3f118ba6f0fa23fc58).
It contains current `master` at `be0a8eb`, is 52 commits ahead and zero behind,
and remains open, draft, clean and mergeable with no reported check runs. The
simulation export UI now follows the user workflow: select the experiment,
choose `Simulation in this AiiDAlab instance` or an external simulation/archive,
select and check the local workflow PK, select optional related openBIS objects,
review the derived results, then use the explicit `Export to openBIS` action.
Reaction-product controls are hidden when that schema type is unavailable.
This UI revision is commit
[`72d93db`](https://github.com/nanotech-empa/aiidalab-openbis/commit/72d93dba81bb0325ea43e55f328ef8dc17a05d6c)
and passed the then-current 250-test safe suite.

[Draft PR #132](https://github.com/nanotech-empa/aiidalab-openbis/pull/132),
commit
[`b0d3101`](https://github.com/nanotech-empa/aiidalab-openbis/commit/b0d3101832da373ea811b419bf1d7d64263dbec7),
is a one-commit, zero-behind stack on #128. It is open, draft, clean and
mergeable, with no reviews, comments or check runs at verification. Profiling
showed that fetching object types took only 0.265 s, while iterating 161 pyBIS
lazy wrappers and accessing their metadata took 23.827 s even though the
returned `Things.df` was already populated. The fix consumes bulk DataFrames,
requests only needed display properties, and defers atomistic-model and
executable inventories until the user selects the external/manual mode. It
retains object-iteration fallbacks for clients without `.df` and caches the
deferred inventory after its first load.

On the live development instance, import of `simulations_widgets` fell from
24.422 s to 1.467 s and construction of the default local-export widget fell
from 15.392 s to 0.178 s. The import widget remained 0.007 s; the first switch
to external mode took 0.823 s and later switches were effectively immediate.
Live checks preserved all 19 experiments, 26 atomistic models and 21
executables with human-readable relationship labels. The focused performance
suite passed 88 tests; the full safe suite passed 254 tests with the historical
`tests/test_watchdog.py` demo excluded. Changed-file Ruff checks, environment
checks and AiiDAlab discovery audits passed. The user verified the faster
browser startup; Fabio's independent browser test remains. **Superseded after
nanotech-empa/aiidalab-openbis#128 advanced:** refresh
nanotech-empa/aiidalab-openbis#132 onto the current
nanotech-empa/aiidalab-openbis#128 head before combined
browser testing or merge.

### AQE 4/AQE 5 simulation exchange compatibility (2026-09-23)

Draft
[aiidalab-openbis#128](https://github.com/nanotech-empa/aiidalab-openbis/pull/128)
has advanced to `a923dd467d46758b0a5d2f44f7ef169e08b79b61`. Commit
`a923dd46` makes optimized-structure detection reuse the existing
AQE-version namespace helper: historical AQE 4 results are read from
`PwRelaxWorkChain.inputs.base`, while AQE 5 results are read from
`inputs.base_relax`. This is deliberately read/import/export compatibility;
the current EMPA calculation lines submit new QE work through AQE 5.

The focused tests cover both relaxation layouts and the optimized-structure
path. The safe suite passed 251 tests with the historical
`tests/test_watchdog.py` import demo excluded, changed-file pre-commit passed,
and read-only representative-node checks extracted relax and both normal/projected
bands properties from AQE 4 and AQE 5 results. Local PKs used during inspection
are intentionally not retained as durable memory.

Temporary
[aiidalab-openbis#131](https://github.com/nanotech-empa/aiidalab-openbis/pull/131)
was closed without merge after its focused commit was moved onto the canonical
nanotech-empa/aiidalab-openbis#128 branch. This keeps the compatibility change on the maintained Python
3.12/openBIS integration line rather than creating a parallel delivery PR.

The performance branch
[aiidalab-openbis#132](https://github.com/nanotech-empa/aiidalab-openbis/pull/132)
remains at `b0d3101832da373ea811b419bf1d7d64263dbec7`. It and the advanced
nanotech-empa/aiidalab-openbis#128 base have diverged by one commit each. Bring
nanotech-empa/aiidalab-openbis#132 up to the current
nanotech-empa/aiidalab-openbis#128 head before combined browser testing or merge; do not drop either the startup
optimization or the AQE-version compatibility commit.

### Stale origin recovery and dev test inventory (2026-09-14)

A self-contained local calculation can acquire an openBIS origin later when
the importer reuses an existing structure. Deleting its dev model then leaves
a stale active `eln` reference; it does not mean the calculation originally
started from openBIS. For structure
`8f3afb63-b001-4c14-9d6e-a9b0e9530b10`, deleted model
`20260912130032945-8643` blocked export. The explicitly authorized recovery
backed up and removed only that active `eln` extra, preserving `eln_origins`,
other extras, attributes, UUID and links. No archived snapshot was rewritten.

The agreed **future PR** must retain the warning/safe stop, distinguish
deletion from denied access/wrong instance/network failure, explain the likely
round-trip history, and offer an explicit confirmed narrow reset with backup.
Then retry export, not the calculation or a duplicate-node import. Old
archives can reintroduce stale extras in a fresh database; this still needs
an explicit recovery policy. Local evidence:
`reports/openbis-stale-origin-recovery-2026-09-14/`. Do not silently clear
references or generalize this one authorized reset.

The authorized September 14 cleanup soft-deleted 37 results, 20 atomistic
models, 18 AIIDA_NODE objects and 103 datasets under trash receipts 519/520.
On September 16 a fresh, separately authorized cleanup removed the repopulated
test graph and its obsolete test experiment: 88 objects, 118 datasets and one
experiment under receipts 521-523. Follow-up cleanup of the earlier BrokenPipe
node and Fabio's test dataset used receipts 524-525; the final empty residue
from the new failed attempt used receipt 526. Every action was soft deletion
after a new inventory and preserved shared software/computers/executables,
concepts and unrelated collections. These are historical receipts, not a
replayable manifest; subsequent successful exports repopulated dev again.

The dev project is `/LAB205_CARBON_NANOMATERIALS/DEV_SIMULATIONS`
(permID `20260914155116707-8745`), alongside 7_AGNR, not the personal space.
Added concepts: Bulk Si `20260914154548016-8743`, Gas phase
`20260914154549056-8744` (classification only, not a physical crystal), and
Monolayer hBN `20260914160524280-8814`; reused existing Au111_concept
`20251013132511364-2921`. Existing concepts were preserved.
The missing-CDXML audit lists 378 concepts in the local
`reports/openbis-cdxml-audit-2026-09-14/molecular-concepts-missing-cdxml.csv`;
this is a dated snapshot, not current inventory.

The 18 workflow descriptions below were updated from the searchable prefix
`Test set for openBIS v20260914` to `Test set for openBIS v20260916`, preserving
pre-existing description text, labels, attributes, extras and links. Marker
text was in descriptions, not extras. Two additional finished workflow
descriptions received the same v20260916 convention: CP2K Replica UUID
`df8264d0-6923-413d-aaea-3977b76fc8ed` and CP2K NEB UUID
`8e5fa4a9-33c1-4dbc-89f9-3f695e52e5cc`; their original descriptions were
preserved below the marker. Durable UUIDs replace local PKs; description
annotations are mutable metadata, not scientific provenance rewriting. Audits:
`reports/openbis-test-set-2026-09-16/` and
`reports/openbis-test-set-neb-2026-09-17/`.

| Case | Workflow UUID |
| --- | --- |
| QE relax bands PDOS vibrations | `39bca312-8c66-41fe-b6ea-9cea6e8a1d9c` |
| QE relax bands PDOS | `a37346c2-a134-4428-b572-1adddd9d50e7` |
| QE band unfolding | `2049ad1a-c0a8-4e85-b93b-9de254871527` |
| CP2K SCF unfolding | `71b7ed76-5816-46f5-954b-5c8ed1854ab5` |
| CP2K SCF unfolding | `97b1a122-08cb-440e-b3d2-be3a7e23d87f` |
| CP2K SCF unfolding | `27d7d7d1-0bc5-4d86-b7e6-1d7ec7c66106` |
| CP2K STM | `9e7e12b6-5c1b-4eca-872a-85c9ab95ec21` |
| CP2K orbitals | `ecf793cf-496b-4323-abc6-0a6b68214a95` |
| CP2K AFM | `b335a736-3c9f-4a70-a77b-f03be081f2df` |
| CP2K PDOS | `886390f5-aad9-42ad-9400-d8b07872128d` |
| nanoribbon 6ZGNR | `e5419648-ef6b-481c-94ab-fbde48821bcc` |
| nanoribbon no cell opt | `b5a71b83-9d01-48e5-acfb-90f17fbf18a3` |
| nanoribbon no spin | `f282af7e-f972-40fd-8df9-f5dbd050b1fe` |
| nanoribbon spin | `3e9d653c-c4ad-4307-8360-e68c7637abf5` |
| CP2K SCF Bader | `2c5b6878-50c2-4327-8c4e-09c327dad6b5` |
| nanoribbon | `c91c22c7-0184-4a38-bd17-3eb9faf63b88` |
| nanoribbon EEZGNR | `d8723417-64b3-48f4-a065-3041c5e688f7` |
| CP2K geo opt C2H4 concept | `6bfe3292-e43c-4a91-96b1-a5d88dc5af54` |

### Scientific preview and metadata contract

Rechecked in source at #126: generated image bytes are proportionally resampled
with Lanczos to a maximum side of 500 px, preserving aspect ratio, not stretched
to a square through widget sizing. Reuse the installed app's scientific plots
where available: nanoribbon bands/DOS and QE bands/DOS/PDOS can share a combined
preview. Missing/old plotting dependencies can select a generic fallback;
inspect the installed source/version before blaming the AiiDA data.

CP2K PDOS previews retain molecular projection and available HOMO/LUMO for both
spin channels. STM selects available maps near -0.5 and +0.5 V with
`gist_heat` (not seismic); constant maps show no contrast. Orbital previews
use available spin-resolved HOMO/LUMO and seismic; AFM uses a grayscale
probe-particle plane nearest tip z = 15 Å. Do not invent unavailable maps or
orbitals. Stored p-tip fraction 0.8 means 20% s + 80% p, not pure s.
SPM mode/settings can contain multiple modes, biases, heights and isovalues.
Preserve total and absolute SCF magnetization when present, including zero,
also on bands/DOS when geometry optimization was skipped.
Charge-analysis objects carry the population-value extract and available Bader
files, not just method names. One vibrational workflow is one object with
Phonons, Phonons + IR, Phonons + Raman, or Phonons + IR + Raman.

### Latest shared importer installation (2026-09-13)

[Importer PR #93](https://github.com/aiidalab/aiidalab-eln/pull/93) was
reverified open at `01e977a67035dd39741b73e3458a919ddfe884fd`.
Install this exact shared package in the same Python 3.12 environment as
the apps, then restart their notebook kernels:

```bash
python -m pip install --upgrade "aiidalab-eln @ git+https://github.com/aiidalab/aiidalab-eln.git@01e977a67035dd39741b73e3458a919ddfe884fd"
python -m pip check
```

One installation serves both Surfaces and nanoribbons; a new instance still
needs openBIS connection configuration. These were instructions, not an
installation performed in the live environment. Neither the optional
importer package nor the separate full openBIS application is bundled into
the two EMPA prereleases. Their notebook integration and matching widgets-base
pin are included; see the
[platform release record](aiida-aiidalab-platform.md#surfaces-a2-and-nanoribbons-a0-publication-2026-09-13).
Widgets-base #820 now uses `f2773b82017d503c40751f9c082f941eef83ee33`,
superseding the earlier `c40ae9d` pin without a runtime-code change.

### Pytest collection polluted the AiiDAlab app root

The empty `/home/jovyan/apps/logs` directory was created during pytest
collection in both observed incidents. Commit
[`33a92c0`](https://github.com/nanotech-empa/aiidalab-openbis/commit/33a92c0)
added top-level statements to `tests/test_process_steps_template_order.py` that
created both `Path.cwd() / "logs"` and `Path.cwd().parent / "logs"`. With the
deployed checkout as pytest working directory, the latter resolves exactly to
the AiiDAlab discovery root. Pytest executes it while importing the module,
even when another test later fails collection.

The timestamps correlate directly with local session commands:

- On 2026-09-07, the suite started at 14:14:59 UTC and the false app directory
  was created at 14:15:00 UTC.
- After cleanup, another active Codex chat ran the suite at 15:11:28 UTC on
  2026-09-09; the directory was recreated at 15:11:33 UTC.

The earlier runtime-only root-cause diagnosis is **superseded**. Anchoring
runtime paths remains correct, but it did not remove this collection-time
write. The focused local fix removes both top-level `mkdir` calls and adds
pytest session-start, collection-finish, and session-finish guards that reject
the false app. Test code must use `tmp_path` or an app-root-anchored path and
must never write through `Path.cwd().parent`.

## Configuration Boundary

`connect_openbis_aiida()` expects the user-level ELN configuration file
`~/.aiidalab/aiidalab-eln-config.json`. A missing file means the ELN connection
has not yet been configured; it is not fixed by moving source checkouts between
`opt/` and `apps/`. The appropriate ELN/configuration app must create it.

This is an external setup step and should be documented only after confirming
the intended user procedure with the application maintainers.

## Validation Evidence

The original end-to-end test used:

- Python 3.12.11.
- AiiDA 2.8.0.
- AiiDAlab 26.5.2.
- ipywidgets 8.1.8.
- widgets-base PR #751 editable checkout.
- `aiidalab-eln` 0.1.4 editable checkout.
- `pybis` 6.9.1.0rc1.

Validated behaviors included:

- `pip check` with no broken requirements.
- Imports of `pybis`, `aiidalab_widgets_base`, and `aiida_openbis` from their
  intended editable paths.
- Notebook imports of `create_samples_widget`,
  `sample_preparation_widgets`, and `utils`.
- Accordion children/title creation under ipywidgets 8.
- Valid JSON for the modified home notebook.
- Later PR #114 hardening checks on 2026-07-28 included
  `python -m compileall src/sample_preparation_widgets.py src/widgets.py`,
  import smoke tests for both modules, and a small ipywidgets accordion
  `children`/`titles` reset smoke test.
- The Fabio stale-title reproduction was checked with a focused widget-level
  smoke test: after a process-step title like `[A] Annealing 1` was removed,
  the accordion titles became empty, and adding a fresh process step produced
  an empty title rather than reusing the previous one.
- The related stale annealing/fire-icon action-prefix fix was additionally
  user-verified in the live UI on 2026-07-30. Local validation in this chat was
  limited to `python -m compileall apps/aiidalab-openbis/src/sample_preparation_widgets.py`
  and `git diff --check -- src/sample_preparation_widgets.py`; `flake8` was not
  available in the active environment.
- For `aiidalab-eln#89`, local `pre-commit run --all-files` passed after the
  workflow and `PCA` import fixes, and GitHub Actions run #332 passed on the
  PR head `96dabec`.

Validation for `aiidalab-openbis#120` on 2026-09-07/08 included:

- `PYTHONPATH=src pytest -q --ignore=tests/test_watchdog.py`: 58 passed, with
  one unrelated `pytz` deprecation warning.
- All changed Python files compiled with Python 3.9.23 and Python 3.12.11.
- Notebook JSON validation passed, `git diff --check` passed, and running the
  log uploader from `/home/jovyan/apps` did not recreate a top-level `logs`
  directory.
- The active test environment was Python 3.12.11, AiiDA 2.8.0, AiiDAlab
  26.5.2, ipywidgets 8.1.8, and pyBIS 6.9.1.0rc1. The separate Python-3.12
  migration branch remains intentionally out of PR #120.
- A controlled repeat export of the CP2K SPM workflow with root UUID
  `9e7e12b6-5c1b-4eca-872a-85c9ab95ec21` reused exactly the same geometry and
  SPM objects in the same openBIS space. Its predecessor geometry workflow UUID
  is `64e3dd79-5040-4f62-b722-116bb1ef7b53`.
- That controlled graph and an earlier failed partial graph were inventoried and
  soft-deleted: 8 test objects and 11 attached test datasets. Shared
  `CODE`/`COMPUTER`/`EXECUTABLE` and real material records were preserved, and a
  follow-up query confirmed the test collection was empty and the deleted IDs
  inactive.
- Fresh live exports were then completed in
  `/LAB205_CARLO.PIGNEDOLI_AT_EMPA.CH/TEST/EXPERIMENT_9`. The QE workflow UUID
  `a37346c2-a134-4428-b572-1adddd9d50e7` produced one geometry, one band
  structure, and two DOS results with previews. The CP2K SPM workflow above
  produced a geometry and SPM result, input/output atomistic models, separate
  archive-backed nodes, previews/raw datasets, the correct scientific chain,
  and links to the selected materials and existing CP2K/cubehandler/stm
  executables on MacBook Pro 7723.
- The CP2K export did not prompt for provenance because all code, computer, and
  executable matches were unique, and it created no duplicate shared inventory.
- An initial CP2K attempt made without selecting an experiment created only
  reusable partial archive/model records; the later valid export completed the
  graph. The new pre-write experiment guard prevents this recurrence.
- A downloaded AiiDA 2.8.0 archive previously passed `verdi archive import
  --dry-run` and skipped UUID-identical entities, confirming provenance
  deduplication without modifying profile storage during the dry run.
- A read-only schema audit reused all ten types, found obsolete
  `GEOMETRY_OPTIMIZATION` and `SPM` aliases absent, and confirmed `SHOW = true`
  and `SHOW_ON_NAV = true` without changing other ELN settings.

Validation of the local app-root guard on 2026-09-10 included:

- With the false directory present, `pytest --collect-only -q
  tests/test_process_steps_template_order.py` stopped at session start with an
  explicit forbidden-discovery-directory error.
- After preserving the empty directory under `/tmp`, the corrected process-step
  test passed all 9 tests.
- Full collection found 75 tests and retained only the known
  `tests/test_watchdog.py` import error; it did not recreate the false app.
- The reusable discovery audit instantiated all 12 visible AiiDAlab apps.

Validation of the shared structure-import stack on 2026-09-12 included:

- 7 focused `aiidalab-eln` importer tests covering filters, available
  representations, SMILES origin, local UUID reuse, thin-archive extraction,
  and lazy connection.
- 39 widgets-base structure tests, including `eln` extra preservation.
- 78 focused `aiidalab-openbis` provenance/export tests; the full current PR
  #120 focused suite reports 131 passing tests.
- JSON and regular-cell compilation for all 12 Surfaces submission notebooks
  and the nanoribbons submission notebook.
- A live widget smoke test with and without `aiidalab-eln`; absence omits the
  importer without crashing, while installed initialization performs no openBIS
  query.
- `pip check` and the AiiDAlab app-discovery audit passed. Surfaces PR #318
  pre-commit CI passed. The nanoribbons local `setup-cfg-fmt` hook remains
  blocked by an ARM64 environment selecting an x86_64 `ukkonen` object; all
  directly relevant notebook and whitespace checks passed.

## Known Failure Modes

- `FileNotFoundError` for `~/.aiidalab/aiidalab-eln-config.json`: ELN not yet
  configured.
- `FileNotFoundError` for `logs/upload_logs.pid`: startup notebook did not create
  the directory; addressed in PR #114.
- `ModuleNotFoundError: custom_widgets`: non-relative sibling import; addressed
  in PR #114.
- `IndexError` in `Accordion.set_title`: titles assigned before children or
  during transient ipywidgets 8 state; addressed and hardened in PR #114.
- Stale accordion titles after removing and re-adding register-preparation
  process steps: title metadata can outlive direct child replacement unless old
  titles are cleared and rebuilt from the current widget list; addressed in
  PR #114.
- `Dropdown` placeholder not visible on the register-preparation tab under
  ipywidgets 8.1.8: addressed by explicitly setting the sentinel value `"-1"`
  when initializing or reloading selection dropdowns.
- Truth-testing openBIS result collections can be unsafe when the object
  implements array-like semantics; use an explicit length check, for example
  `len(observables_ids) > 0`, when deciding whether observables exist.
- Passing raw dictionaries for the old quantity representation caused
  `class java.util.HashMap cannot be cast to class java.lang.String`. The final
  schema uses dedicated REAL properties instead; the JSON-serialization
  workaround is superseded and should not be restored.
- Passing a collection permID where pyBIS expected a space code caused
  PostgreSQL `column t0.perm_id does not exist`. Resolve the selected
  collection's project space before creating simulation objects.
- Attaching `_aiidalab_created` through normal pyBIS attribute assignment tried
  to persist it as a server property. Use `object.__setattr__` only for this
  client-side marker.
- `ValueError: Did not find logo in logs metadata`: pytest collection can
  execute a test module's top-level `Path.cwd().parent / "logs"` write and
  create a false app. Preserve filesystem/session evidence before cleanup,
  remove import-time writes, and audit the discovery root before and after
  tests. Runtime paths must also remain app-root absolute.
- An export is not transactional across all openBIS objects and datasets. A
  failure can leave a partial graph. Earlier development tests soft-deleted
  partial objects before retry; that workaround is superseded for supported
  AiiDA exports by the recovery contract above. Any separately authorized
  cleanup must remain narrowly scoped and protect out-of-scope shared records.
- `ElnConfigureWidget` is not exported by the installed
  `aiidalab-widgets-base` 3.0.0a3. The supported configuration UI comes from the
  `aiidalab-eln` app; do not restore the removed widgets-base import.

## September 26 legacy release and maintained stack refresh

### Legacy production safeguard

Published stable [aiidalab-openbis v0.1.0](https://github.com/nanotech-empa/aiidalab-openbis/releases/tag/v0.1.0)
on 2026-09-26 at 10:48 UTC from unchanged `master`
**`e7ad48caf75fbc4831a5e603a844cd3780c68f00`**. The existing package version
was already 0.1.0; no earlier official openBIS release/tag was found. This
release explicitly preserves **Python 3.9 / AiiDA 2.6**, not 2.8.

Fabio Lopes (`@fabioacl`) was notified in the
[release/modern-master note](https://github.com/nanotech-empa/aiidalab-openbis/pull/128#issuecomment-5845603149).
The user will ask him to pin production to `v0.1.0`, not follow `master`.
**Production pin confirmation is still outstanding.** The tag preserves source,
not dependency resolution, image contents or database schema; keep the tested
legacy runtime as well. No production deployment, schema migration or modern
master merge was performed. Create a maintenance branch from this immutable
tag only if a legacy fix is actually needed.

Release checks: declared requirements permit Python 3.9/AiiDA 2.6, 47 tracked
Python files parsed with Python-3.9 syntax rules, and pinned dependency metadata
and an RDKit cp39 wheel were inspected. **No fresh Python-3.9 runtime, browser
or production test was performed** in the Python-3.12 instance. The related
`aiidalab-eln` release remains 0.1.4; no ELN release was created here.

### Canonical PRs, not an alpha assembly

`integration/openbis-py312` is the explicitly maintained consolidated
implementation branch for #128. This named exception must not be confused with
derived alpha assemblies such as `integration/surfaces-v2.0.0a0`, which must
never receive implementation PRs. Preserve the current stack:

| Canonical PR | Head branch -> base | Verified head |
| --- | --- | --- |
| [nanotech-empa/aiidalab-openbis#128](https://github.com/nanotech-empa/aiidalab-openbis/pull/128) | `integration/openbis-py312` -> `master` | `baa05fef604b8862c75f839a24415f94f9fcc044` |
| [nanotech-empa/aiidalab-openbis#132](https://github.com/nanotech-empa/aiidalab-openbis/pull/132) | `performance/lazy-openbis-simulation-startup` -> `integration/openbis-py312` | `46ed357c8c48d101318096bba16a890695f41eaf` |
| [nanotech-empa/aiidalab-openbis#133](https://github.com/nanotech-empa/aiidalab-openbis/pull/133) | `feature/product-cxsmiles` -> `performance/lazy-openbis-simulation-startup` | `78765ca6050d6c0fd19a38730c2621915439cd8d` |

All three remain **open drafts**. The refresh preserved merge parents and
review history; #132/#133 were pushed atomically, not rebased or force-pushed.
Authoritative GitHub file lists and all added/removed patch lines matched the
tested local branches (44, 5 and 24 changed files respectively). No installed
app switch, notebook-kernel restart, schema mutation or alpha-pin change followed.

- **#128:** preserved master's uploader restart while anchoring script/PID paths
  and subprocess `cwd` to the app root. Added mocked startup/PID-state and
  component-type regressions; fixture omissions were fixed. **266 tests passed**.
- **#132:** resolved `src/utils.py` while retaining bulk DataFrame/records
  retrieval and both component/instrument collection metadata. Regression
  asserts that the bulk path does not iterate lazy objects; fallback remains.
  **270 tests passed**.
- **#133:** resolved schema documentation while preserving Fabio's
  MechanicalTransferPress/PlasmaCleaner equipment/settings and the approved
  molecule/simulation target. Did not resurrect retired
  MinimumEnergyPotential/PotentialEnergyCalculation definitions. Scientific
  search/schema/runtime behavior was not rewritten for the merge. **308 tests
  passed, two setup errors** from missing chatbot dependencies; **33 focused
  merge/schema/search tests passed**. This is not a fully green suite.

The broad command excluded the external watchdog demo:
`python -m pytest -q --disable-warnings --ignore=tests/test_watchdog.py`.
Installing the declared `langchain-core==0.3.76` and missing transitives
resolved the first missing import without changing pre-existing package
versions; `pip check` stayed clean. The two chatbot tests then exposed missing
`langchain`, with Google/OpenAI/Chroma integrations also requiring assessment.
The full chatbot dependency chain and tests remain unfinished; no requirement
file was loosened to conceal this.

The first lifecycle batch is incorporated here: close owned preview/form/image
widgets and observers, retain shared manual-molecule cards/accordion state,
discard pyBIS stdout without an accumulating `StringIO`, and remove the
unbounded one-use chemical-query cache. This is not a complete viewer/ORM audit
or proof of bounded production RSS. `redirect_stdout` is still process-global.

Practical recovery notes: a single-branch clone's default fetch did not update
the PR tracking refs; explicit branch refspecs were required. GitHub briefly
returned cached old heads/unknown mergeability after pushes; verify the exact
pushed SHA before reacting. Local lifecycle worktrees share their Git directory
under `/tmp/empa-lifecycle-audit-PHrKnj/aiidalab-openbis/.git`; do not remove that
temporary-looking directory while those active worktrees depend on it.

### Next gates

Confirm Fabio's production tag/runtime pin before moving modern `master`.
Complete or explicitly isolate chatbot dependency tests, then browser-test the
combined export/import/startup/search flow. Merge reviewed feature PRs in the
declared stack order, preserving #133's dependency on #132 and #132's on #128;
do not reinterpret a successful conflict resolution as approval or deployment.
The other chat has now pushed the CP2K unfolding #199 work and notified Sasha;
its remaining CI/review/deployment gates are tracked in
[CP2K unfolding](cp2k-unfolding-sparse-overlap.md), not an indefinite “other chat
still working” blocker.

## Shared finite CDXML fix (2026-10-10)

The shared widget pin in
[nanotech-empa/aiidalab-openbis#133](https://github.com/nanotech-empa/aiidalab-openbis/pull/133)
is now `8dcd4feb571eb42ba2277ae8e01ddfcb1ab3e4a0` from
[nanotech-empa/aiidalab-widgets-empa#11](https://github.com/nanotech-empa/aiidalab-widgets-empa/pull/11),
stacked on metadata-only nanotech-empa/aiidalab-widgets-empa#10. The openBIS head is
`06ecbeea09acd0690b092c04b1e9aa0c7f08e0cd`, still open draft on the existing
#132 base and installed for testing. The shared renderer API is unchanged.

The new importer behavior preserves graph-required H in finite crowded
drawings and offers optional rigid cyclic-block/methyl torsions. It does not
extend the openBIS ASE-to-CDXML generator to nonplanar or periodic 3D graphs:
that generator retains its separate planar C/H scope. Finite model preparation
and molecular-concept structural identity remain separate operations.

The two focused generated-sketch tests passed with the new widget. This
session performed no live openBIS write or schema operation and did not rerun
the previously recorded 313/98-test suites. Full numerical/chemical evidence,
Surface integration heads and limitations are recorded in
[the platform topic](aiida-aiidalab-platform.md#finite-cdxml-steric-relief-2026-10-10).
No component/app PR was merged, and no release was published.

## Shared graph validation and periodic search (2026-10-11)

This supersedes the October 10 widget/consumer heads, not its dated finite
steric evidence. Canonical openBIS
[#133](https://github.com/nanotech-empa/aiidalab-openbis/pull/133) and the
installed app are `209a81615f002f72238bd7d2a5c8f7bc44fb5065`, pinning
EMPA widgets [#12](https://github.com/nanotech-empa/aiidalab-widgets-empa/pull/12)
at `8a85258bbb449ff99c1d0ee302fd4b6ae887c254`.
Both remain open draft, and #133 retains its #132 base; state and installed
heads were rechecked October 12. No live schema, concept/model relationship,
creation/deletion or production rollout was performed in this update.

Search and CXSMILES now consume the importer's shared typed chemistry/repeat
reader and multi-drawing selection. Periodic keys use opaque canonical
labelled three-/five-cell quotient covers rather than depending on RDKit
re-kekulizing a finite drawing's context-dependent aromatic flags. Fingerprints
use open capped fragments with diagnosed parent/one-repeat fallbacks.
CXSMILES decoding restores finite Kekule orders before bulk perception.
Index format v3 rebuilds older caches. Assigned/unsupported periodic stereo
and unreadable finite input receive diagnostics. Query preview still uses the
submitted drawing, not an internal cover.

Nine supplied SGNR repeats now retain the same formula/interpretation through
cleanup, model creation and CDXML/CXSMILES identity. One source contradicts
per-site H/periodic valence and remains blocked; do not force a match by dropping
H or inventing bonds. Labels, dative bonds and radicals are shared with PNG
rendering. The ASE-to-CDXML generator retains its separate supported planar
C/H scope; a broader importer does not broaden the generator automatically.

October 11 checks passed 111 affected openBIS cases and 30 final parser/search
cases (overlapping counts). The installed Surface notebook separately passed
Store/reload, document/metadata links, PK feedback and shared identity for the
nine consistent repeats in a temporary AiiDA profile. Complete chemical,
stereo and provenance limits are in
[the platform checkpoint](aiida-aiidalab-platform.md#cdxml-chemistry-periodicity-and-provenance-hardening-2026-10-11).
No full live-dev inventory or production ChemDraw/ChemAxon round trip was
rerun here. A Git-synchronized descriptor cache remains proposed future work;
it must preserve the live authoritative-manifest check.

## Open Follow-Ups

- Keep openBIS #133 draft in its #128/#132/#133 series while reviewing the
  shared widget #10 -> #11 -> #12 and recovered Surface #327 consumers. Replace the temporary
  exact widget commit with an appropriate released floor only after the
  renderer/importer API is actually released and tested.

- Review and land draft aiidalab-openbis#133 after refreshing its stacked base
  as needed. Before production use, independently round-trip representative
  finite and periodic examples through ChemAxon/ChemDraw and plan the
  dev/production schema migration from stale deployed types/fields to the
  normative target.
- Browser-test the integrated generator/search/create flow from both precursor
  and product selectors. The first `PRODUCT_COLLECTION` population must still
  use a reviewed GNR; the completed precursor test does not substitute for it.
  Keep the current automatic generator limited to supported planar C/H
  structures with exactly one bonded periodic direction until additional
  elements or periodicities have explicit graph and valence rules.
- Resolve the four dated dev CDXML parse failures. The per-AiiDAlab index now
  validates a live openBIS manifest on every search, so correctness no longer
  depends on a manual refresh. A Git-synchronized, automatically published
  descriptor cache remains a possible scale optimization for production, but
  it must contain no credentials/raw authenticated payloads and must not replace
  the live openBIS authority check. Image-only recognition and PNG similarity
  search remain outside the agreed SMILES/CDXML input scope.
- The pre-create full refresh narrows duplicate races but cannot prevent two
  users from creating the same structure simultaneously. Add a server-side
  unique structural key, lock, or idempotent creation mechanism if strict
  concurrent uniqueness is required.
- The #128/#132/#133 conflict resolution and stacked refresh completed on
  September 26 at the exact heads above. Next have Fabio
  browser-test nanotech-empa/aiidalab-openbis#132; if accepted, merge it into
  nanotech-empa/aiidalab-openbis#128 and then merge that integration PR into
  `master`. Do not close nanotech-empa/aiidalab-openbis#128 as superseded
  because it is the integration base.
  Fabio Lopes still owns the archive reimport check. Repeat the formerly failing
  large upload enough times to compare intermittent behavior;
  nanotech-empa/aiidalab-openbis#127 diagnostics
  may affect scheduling and do not establish a BrokenPipe fix. Do not repeat
  the completed dev schema retirement or any cleanup manifest.
- Before production, replace the mandatory convergence checkbox with an explicit
  no-default Yes/No control, keep No exportable, add diagnostic-log retention,
  and implement the confirmed stale-origin recovery UI as separate focused work.

- Complete broader manual coverage of historical workflow variants in draft PR
  #120. Molecular-dynamics extraction and Quantum ESPRESSO non-collinear
  metadata remain future work because supported representative workflows are
  not yet available.
- Startup slowness is addressed in focused draft PR #132 through bulk pyBIS
  retrieval and lazy inactive-mode inventories. The remaining gate is Fabio's
  browser test followed by the #132 -> #128 -> `master` merge sequence.
- Merge the provenance stack in dependency order after review: widgets-base
  #820 and shared importer #93; draft simulation exchange #120 before stacked
  export-origin PR #123; then application integrations #318 and #87 as their
  dependencies become available.
- Keep representation availability honest. A concept with SMILES but no raw
  CDXML may offer SMILES-generated 3D geometry, but must not label any
  reconstructed planar fallback as the original CDXML.
- PR #114 remains open and merge-conflicted against `master`; its relevant
  package/widget fixes are integrated in #128. Review the consolidated result
  rather than merging #114 independently without re-resolving current code.
- Continue excluding numbered Jupyter/Appmode notebook copies from every
  repository. Do not treat ignored runtime copies as source.
- Rotate any development openBIS token exposed during interactive testing;
  credentials and authenticated payloads must never enter repositories,
  comments, logs, or living memory.

## November 6: ORCA whole-entry export

**Historical PR state:** the November 7–11 continuation above supersedes the
ORCA merge status and shared-export head below; older validation keeps its date.

**Verified November 6, 2026.** [ORCA #38](https://github.com/nanotech-empa/aiidalab-orca/pull/38)
at `3de76cadf6bce05a304d56546e96df85013b53b5` delegates to
[openBIS #153](https://github.com/nanotech-empa/aiidalab-openbis/pull/153)
at `8f67e5a84be075b39458c0b9dddb575ec4a4fd4d`. Both are open drafts;
#38 is based on ORCA PDOS #37, #153 on openBIS #133
(`209a81615f002f72238bd7d2a5c8f7bc44fb5065`). The older #128/#132/#133
modern stack is still open/draft; #128 now conflicts with master and must be
refreshed deliberately before integration. This feature does not authorize
merging that stack or altering the retained Fabio/ELN gates.

The latest published legacy release is
[v0.1.2](https://github.com/nanotech-empa/aiidalab-openbis/releases/tag/v0.1.2),
published November 6. The November 4 statement that v0.1.1 is the latest
snapshot is superseded; publishing v0.1.2 did not merge the modern simulation
stack. No release was created by the ORCA export task.

### Entry scope and scientific records

The user requires the QE-style shared exporter: ORCA passes a geometry/SCF
workflow UUID, and the common form immediately exposes experiment and molecule/
material context plus one combined review. It automatically splits completed
analyses connected to that exact stored geometry into pertinent categories,
including independently submitted siblings. A different optimized geometry
starts a separate entry. Labels and chemical formulas do not establish scope.
Preview, executable preflight, publication and recovery share the scope; changes
after review require a refreshed review before any publication.

| Stored ORCA result | Existing openBIS category |
| --- | --- |
| Geometry optimization | `GEOMETRY_OPTIMISATION` |
| Fixed-geometry SCF | `ENERGY_CALCULATION` |
| SCF projected orbital DOS | `DOS`, with PDOS true |
| Harmonic IR/Raman | `VIBRATIONAL_SPECTROSCOPY` |
| Orbital cubes, Dyson/Kondo cubes/maps and saved map figures | `SPM_SIMULATION`, orbital mode |
| QRO/UNO preparation, complete multiroot CASCI, Dyson transition table, Kondo exchange | Labelled `UNCLASSIFIED_SIMULATION`, structured data in archive |

UNO occupations are not an energy DOS; QRO labels are not recast as Kohn-Sham
energies. A multiroot CASCI table is not flattened into one scalar energy.
XPS/research workflows without adapters remain unsupported. The authoritative
model is [docs/openBIS_schema_documentation.md](https://github.com/nanotech-empa/aiidalab-openbis/blob/feature/orca-simulation-export/docs/openBIS_schema_documentation.md),
with `docs/simulation_object_types.md` as companion. Both were updated; this
adapter introduces no new objects/properties, vocabulary or server migration.
Future new classes must update those documents and their code/models,
provisioner and agent instructions together.

Only AiiDA-stored results are exported: retrieved files, compact arrays, reduced
cubes and already-retrieved wavefunctions. Full remote/stashed files remain
external references. Export does not open transports, retrieve, regenerate,
stash or submit work. Each main process keeps its own single-root archive and
scalar `WFMS_UUID`; whole-entry review creates no synthetic parent and does not
revive `AIIDA_ROOT_UUIDS`. Shared server matching and duplicate/recovery paths
remain authoritative. Import the related source/reference/state/spatial records
together to restore a complete workspace through UUID deduplication.

### Cross-app bridge, deployment and validation

`aiida_openbis.export.make_export_widget(source_uuid)` opens the common
`ExportSimulationsWidget`; the ORCA host passes only the UUID. The bridge can
load the installed openBIS checkout without pip-installing its absent legacy
chatbot stack. Relative imports plus an isolated package namespace preserve
another app's generic `src` module. Configuration files are resolved from the
real app root, not the caller notebook's directory.

**Superseded prototype:** ORCA-specific Find/Inspect/Review gateway buttons and
a manual one-calculation selector. They hid the established context controls
and omitted CASCI/cube siblings. A scratch result-widget notebook missed the
canonical host's import collision; final validation uses the tracked ORCA
notebook through normal app launch and its actual visible navigation. Old
kernels can cache earlier classes from the same checkout; this alone does not
prove differing branches. Never edit numbered Appmode runtime copies.

The installed preview preserves dirty ORCA QPU/DMRG/XPS source and unrelated
research states. No dependency installation, daemon restart or AiiDA config
change was needed. Python 3.12.11, AiiDA 2.9.2, ipywidgets 8.1.8 and AiiDAlab
26.6.0 remain the local runtime; 26.9 is the declared app baseline.

337 shared tests passed, excluding the historical upload-at-import demo and
two unchanged legacy agent tests requiring unavailable `langchain`. Changed-
file checks passed. New tests cover independent siblings, exact geometry
boundaries, stale-review rejection before writes and foreign-`src` isolation;
existing stateful interruption/retry tests stay green. Actual allyl archive
round trip in disposable storage restored 101 UUID-deduplicated nodes, PDOS,
all CASCI roots and three reduced cubes from four single-root archives.
The final canonical browser review shows all five scientific records together
and verifies context controls, destination-preserving refresh and normal page
flow. Existing user sessions were preserved; owned test sessions/copies were
closed/removed. No live Export action, server/schema write or new scientific
calculation was performed during exporter validation. Other saved SCF,
vibrational, Dyson/Kondo cube/map and saved-figure records passed read-only
adapter schema/inventory checks.

**Remaining gates:** real user acceptance/live export, receiving-instance import
and missing external-file handling, plus authorized parent-stack refresh and
review. Passing local tests is not evidence that the modern stack is merged,
released or production-deployed. See [the ORCA handoff](aiida-aiidalab-platform.md#november-6-orca-pdos-and-shared-openbis-export)
for the scientific example, source preservation and PDOS-worker limits.

## November 4: Fabio hold and importer history

**User decision remains active:** Fabio has further changes for Python 3.9 /
AiiDA 2.6.3; wait before final ELN/openBIS legacy snapshots and modern merges.
Do not assume the September openBIS v0.1.0 snapshot contains his later work.
openBIS v0.1.1 was published October 27 with #139/#140/#141/#143; later
legacy work is not covered by that snapshot. ELN #95 (head
`6136eb2328de2752c8067ac582f3c1c9053c602d`) prepares v0.1.5 but explicitly
awaits Fabio and remains untagged. ELN v0.1.4 is still the published selection.
The current held openBIS chain is #128 `baa05fef604b8862c75f839a24415f94f9fcc044`
→ #132 `46ed357c8c48d101318096bba16a890695f41eaf`
→ #133 `209a81615f002f72238bd7d2a5c8f7bc44fb5065`, all draft. ELN shared
importer #93 is open; #94's sklearn requirement is merged. widgets-base #820
remains open at `f2773b82017d503c40751f9c082f941eef83ee33`. This source/status
refresh does not establish browser/schema/round-trip acceptance on new heads.

Surfaces #318 and Nanoribbons #87 remain held consumers. At Sasha's request,
#318 was rebuilt as **one focused commit** on current master, removing hundreds
of inherited/propagation commits while preserving the existing PR/discussion.
Its current head is `2afb10b898994fdffeca960a30e87d1254e9d19a`: optional importer
wiring in 12 canonical notebooks plus regressions (13 files / 191 added lines).
All other notebook source/metadata/output and current Poisson/layout/dependency
behavior were compared against master. Eighty focused checks and both core-range
CI jobs passed. Cleanup did not merge, install or perform openBIS writes.

Prefer batching parent refreshes and reviewing focused final diffs; squash at
final merge does not itself clean an open feature branch. Rebase descendants
after squash-merging a parent and use a preserved old head plus exact
force-with-lease for an authorized rewrite. The canonical shared rule is
[PR62](https://github.com/nanotech-empa/aiida-aiidalab-dev/pull/62), merged on
November 4 as `c6788562ce500fc44b3b44c363a68d1518510331` (the earlier draft
status is superseded). The [platform handoff](aiida-aiidalab-platform.md#november-4-empa-merge-and-release-continuation)
owns the completed non-ELN app merges and the separate legacy-version policy.

## Update History

- 2026-12-02 — [Experiment selection and local acceptance](#december-2-experiment-selection-and-local-acceptance).

- **2026-11-28:** Verified the merged Fabio-schema/classified-export pair and
  linked the complete assistant-chat PR audit. Preserved the distinction
  between new automatic export behavior, historical objects and server rollout.

- **2026-11-27:** Added the live demo's schema, microscope pathways and
  volume repair, and reconciled the merged search/import/publication actions
  with actual installed revisions and acceptance evidence.

- **2026-11-18:** Added native PythTB stored-result/single-root archive and actual post-VPN GUI review without publication; retained unpublished source/companion work. Recorded cross-user Data.source design limits and corrected PR832 to maintainer-merged but unreleased.

- **2026-11-14:** Legacy ELN0.1.5 published immutably before modern ELN/openBIS integration. Modern stack aligned with real supported dependencies; production writes/releases and external reviews remain separate. Earlier dated science retains its original source identity; no test was rerun by this memory update.

- **2026-11-11:** Recovered the CASSCF/correlation adapter continuation, rechecked draft #153's exact head and retained whole-entry/stored-data/schema boundaries plus unresolved live-export acceptance.
- **2026-11-06:** Added ORCA whole-entry scope/category/storage contracts,
  canonical companion heads and actual app validation; recorded the import
  collision/final bridge and unchanged live-schema boundary. Reverified legacy
  v0.1.2, the modern-stack hold/conflict and merged shared policy PR62.

- **2026-11-04:** Reaffirmed Fabio’s old-runtime/final-snapshot hold, refreshed exact modern/importer heads, and recorded focused Surfaces #318 history cleanup without merge or browser/schema acceptance.

- **2026-10-12:** Recorded the shared typed graph/periodic reader, CDXML/CXSMILES
  identity and v3 index invalidation, updated #12/#133 exact pins and installed
  sources, October 11 affected tests and diagnosed contradictory repeat.
  Preserved earlier live-schema/browser evidence and the pending Git-cache idea.

- **2026-10-10:** Recorded finite H retention and optional torsion preparation
  in the shared importer; the automatic generator's planar C/H scope remained separate.

- **2026-10-09:** Recorded shared CDXML rendering and PNG/export agreement,
  the new exact widget dependency, installed draft #133 head, recovered
  Surface consumer and validation scope. Retained dated dev205 evidence,
  production round-trip gates and the Git-cache proposal.

- **2026-09-26:** Recorded stable legacy `v0.1.0`, its exact source and limited
  validation, Fabio's still-pending production pin, refreshed canonical
  #128/#132/#133 heads and merge regressions, first lifecycle fixes, incomplete
  chatbot dependencies and the new modern support policy. Superseded the
  pending #132 refresh and avoided implying that pushed heads were deployed.

- **2026-09-25:** Superseded the prototype-only and missing-creation state of
  #133. Recorded the integrated reviewed CDXML generator, in-memory search,
  dev205 create/attach/reindex/select test and cleanup, explicit 300-pixel
  aspect-ratio scaling, automatic live-manifest cache synchronization,
  multiuser behavior, validation, remaining concurrent-creation race, optional
  future Git-distributed cache and production/product-collection gates.

- **2026-09-24:** Recorded draft aiidalab-openbis#133, the versioned
  SMILES/CDXML search, the normative one-`MOLECULE`/two-collection schema,
  optional multivalue molecule parents required by #130, SMILES/CXSMILES roles,
  the separation from `ATOMISTIC_MODEL`, removal of retired simulation
  definitions, validation, deployment gaps and the
  remaining reconstruction/ChemAxon/production work. Explicitly recorded that
  the target `.md` and approved decisions outrank stale `dev205` definitions.

- **2026-09-23:** Moved AQE 4/AQE 5 relax-namespace export compatibility
  from temporary nanotech-empa/aiidalab-openbis#131 into canonical
  nanotech-empa/aiidalab-openbis#128 at `a923dd46`, recorded focused
  tests/read-only checks, and marked nanotech-empa/aiidalab-openbis#132 one
  commit behind the advanced base.

- **2026-09-23:** Recorded the local periodic CDXML reconstruction/editor and
  read-only openBIS structural-search prototypes, graph and valence decisions,
  user-verified ChemDraw/importer behavior, dev index snapshot, corrected
  logging/preview failures, similarity scale, and production follow-ups.

- **2026-09-23:** Recorded #128 alignment with current `master`, the reordered
  export workflow, focused startup PR #132, the verified pyBIS lazy-wrapper
  bottleneck, bulk/lazy implementation, before/after timings, live inventory
  checks, 254-test validation and the intended nested merge order.

- **2026-09-17:** Recorded successful six-root browser publication, successful
  instrumented 1.5 GB upload with timing caveat, #127 safe diagnostics, #128
  Python-3.12 integration and validation, updated test-set descriptions, fresh
  cleanup receipts, and deferred convergence/log-retention/reimport work.

- **2026-09-16:** Recorded #125/#126, scalar-root splitting/review/recovery,
  215-test validation and limits, completed dev schema retirement, distinct
  multivalue and large-upload evidence, stale-origin recovery policy, test-set
  UUIDs and dev inventories. Corrected the outdated Executables collection and
  multiroot contract; preserved scientific preview requirements.

- **2026-09-13 (session close):** Added recoverable export #124 and its validation
  limits, archive/extras preservation policy, object-documentation snapshot,
  the exact shared importer installation, and published EMPA integration links.

- **2026-09-13:** Recorded relationship extras on reused structures, automatic
  molecule-selector population, and the null-parent regression/fix in PRs #93
  and #123. Clarified that manual concept selection is applied after export;
  recorded focused tests, importer CI, and the user's successful retry report.

- **2026-09-12:** Updated simulation exchange through PR #120 commit
  `64a2dd7`: eleven result types, concrete result-producing UUID identity,
  `AIIDA_ROOT_UUIDS`, minimal archive blocks, expanded QE/CP2K/nanoribbon/
  BandUPpy/MEP/SPM/vibrational metadata, scientific previews, and current
  validation/open limitations. Added the shared optional structure importer and
  provenance round trip across PRs #93, #820, #123, #318, and #87, including
  the user-verified CDXML/SMILES availability behavior.

- **2026-07-30:** Initial import; PR and release states re-verified.
- **2026-07-30:** Added July 2026 `aiidalab-openbis#114` ipywidgets 8 bugfix
  details, the decision to drop ipywidgets 7 compatibility, validation
  evidence, and the simulation-object draft branch reference.
- **2026-07-30:** Added the durable `aiidalab-eln#89` CI failure chain and
  Fabio Lopes's register-preparation stale-title reproduction/fix evidence.
- **2026-07-30:** Added the follow-up register-preparation stale action-icon
  verification and the source-level Python 3.9/ipywidgets 7 compatibility note
  for that specific fix.
- **2026-09-03:** Added the new simulation schema contract, interactive
  code/computer/executable resolution, archive import and data-download
  semantics, development openBIS provisioning, PR #120 state, Python 3.9/3.12
  validation, known partial-export failure boundary, and open round-trip work.
- **2026-09-08:** Updated PR #120 through `e21390d`; recorded Fabio's review
  integration, per-space/result-role identity, corrected computer collections,
  editable previews, pyBIS identifier/property lessons, app-root logging and
  no-scroll fixes, missing-experiment guard, 58-test validation, controlled
  cleanup, fresh QE/CP2K live exports, and the remaining import/download and
  performance work.
- **2026-09-10:** Corrected both false `logs` app incidents to the verified pytest-collection root cause; recorded cross-chat timestamp evidence, the local guard, validation, and the superseded runtime-only diagnosis.
