# AiiDA/AiiDAlab Living Memory

## Command Triggers

To create or incrementally update memory, say:

> update live memory

The command performs either an initial import or an incremental update. For an
incremental update, it records only information that is new, corrected,
superseded, or newly verified. The full fallback instruction is in
[PORT_CHAT_PROMPT.md](PORT_CHAT_PROMPT.md).

To query memory without changing it, say:

> check live memory

When used alone, the next question is answered in memory-query mode. It can
also be used inline as `check live memory: <question>`. Relevant mutable facts
are re-verified before being presented as current.

This directory is the durable, shared memory for development sessions across
the EMPA AiiDA/AiiDAlab ecosystem.

The skill and its references describe **how to work**. These topic files record
**what happened**: decisions and rationale, repository relationships,
compatibility targets, scientific assumptions, implementations, validation
evidence, failed approaches, known limitations, and open follow-ups.

## Topic Index

| Topic | Scope |
| --- | --- |
| [AiiDA/AiiDAlab platform and repositories](topics/aiida-aiidalab-platform.md) | Runtime compatibility, repository topology, app installation, provenance, GitHub workflow, and connected infrastructure |
| [ELN and openBIS integration](topics/eln-openbis.md) | `aiidalab-eln`, `aiidalab-openbis`, ELN configuration, widgets-base compatibility, and releases |
| [QE and BandUPpy unfolding](topics/qe-banduppy-unfolding.md) | QE supercell band unfolding, BandUPpy, AiiDA workflows, AiiDAlab submission/search/viewer notebooks, and HPC execution |
| [CP2K unfolding and sparse overlap](topics/cp2k-unfolding-sparse-overlap.md) | Sparse CP2K overlap parsing, localized-basis unfolding, workflow provenance, CLI migration, validation, and production scaling |
| [CP2K SPM tools and skewed cells](topics/cp2k-spm-skew-cells.md) | STM/STS and orbital post-processing, non-orthogonal cells, FFT extrapolation, visualization geometry, and Daint codes |
| [Spin-polarized systems](topics/spin-polarized-systems.md) | Cross-cutting spin behavior and validation for SIESTA, QE, BandUPpy, CP2K, SPM tools, and viewers |
| [ITensor spin chains and model Hamiltonians](topics/itensor-spin-chains.md) | Spin/Hubbard graph input, ED/DMRG validation, CPU scaling, checkpointed spectra, adaptive Daint allocation, and AiiDA provenance |

Categories are navigation aids, not ownership boundaries. A session may update
several topics. Put the detailed fact in its primary topic and add concise
cross-links from related topics.

## December 24 SIESTA handoff

Start with the [workbench, installation and recovery](topics/aiida-aiidalab-platform.md#december-24-siesta-workbench-and-recovery),
[NH₃ inversion checks](topics/aiida-aiidalab-platform.md#nh3-inversion-with-seven-images)
and [site moments and spin projections](topics/spin-polarized-systems.md#december-24-siesta-starting-moments-and-projections).
The [assistant handoff](topics/aiida-aiidalab-platform.md#siesta-and-the-embedded-assistant)
distinguishes a draft from a submitted calculation. The December 22 run
provides a complete example with both endpoint relaxations.

## December 24 A2 project handoff

For A2, start with the [scientific decisions and experiments](topics/spin-polarized-systems.md#december-24-a2-spin-and-dyson-benchmarks)
and [execution and app handoff](topics/aiida-aiidalab-platform.md#december-24-a2-execution-and-app-handoff).
The project workspace holds a private `A2_LIVE_MEMORY.md` with the numerical
tables and pointers to the archived runs. Check that record before repeating
an experiment. The December 2 provisional triplet and pending large-space
results below are historical snapshots.

## December 2 cross-chat reconciliation

Start with the [catalog delivery and release baseline](topics/aiida-aiidalab-platform.md#december-2-catalog-delivery-and-november-release-baseline), [ELN export destination](topics/eln-openbis.md#december-2-experiment-selection-and-local-acceptance) and [A2 fixed-space validation](topics/spin-polarized-systems.md#december-2-neutral-a2-phoenix-sampling-and-the-fixed-space-check). The application integration requested in the skill-design chat shipped in assistant 0.3.0. The five external packages still come from the pinned Qiskit repository. Developer memory, local Codex skills and the per-user embedded assistant store have distinct update paths.

Coverage was the current skill-design conversation plus six other local user conversations active or touched since November 27: the GUI/release campaign, quantum prototype, openBIS closure, Structure Editor/QE-PP, stored-calculation diagnosis and legacy Daint uenv lookup. The latter two ended with previously recorded material. Related desktop installation/fixture work was available through shared handoffs and Git, not every desktop conversation. Resumed turns were counted once; automated reviews and internal reasoning were excluded. The prior [November 28 publication audit](topics/aiida-aiidalab-platform.md#november-28-assistant-chat-publication-audit) already covered the sixteen merged assistant-related PRs.

Before this update, the Codex developer package matched all 27 files at `69fa94c`; 25 of 27 still matched the fetched main `5d2579f`. The differences were the developer entry point and the relocated pyBIS lookup guide. All 40 files of the five installed Qiskit packages matched the pinned upstream commit `d031f752a3a088d66b9fdc2a0756814afb1054ea`, also its December 2 main head. The five EMPA end-user skills were available in the catalog and absent from this Codex skill directory. Installed assistant 0.3.0 carried all ten entries in its seed; this user's default embedded store had no `user-skills/` directory at inspection. Prior isolated GUI installations belong to their test stores.

## Work and repository routing

The November 28 [assistant-chat closure audit](topics/aiida-aiidalab-platform.md#november-28-assistant-chat-publication-audit)
verified that all sixteen associated PRs are merged. In particular, the
scientific assistant PR was merged on November 19; its earlier draft/unmerged
description is superseded. The [export/schema handoff](topics/eln-openbis.md#november-28-export-and-schema-publication-audit)
records the merged Fabio convention and classified exports. Deferred live audio,
actual SSH recovery acceptance and the original scientific observations remain
distinct follow-ups, not unpublished implementation. Before this correction,
all 27 installed developer-skill files matched canonical main `7009452`; the
stale status existed in both copies. This audit covers the present chat and its
recorded reports, not every later campaign or desktop conversation.

For the November 27 handoff, start with
[deployment, provenance and assistant](topics/aiida-aiidalab-platform.md#november-1927-deployment-and-assistant)
and [openBIS microscopy, archive import and publication](topics/eln-openbis.md#november-2527-openbis-microscopy-demo-and-assistant).
Those sections supersede the draft and unpublished states in the November 18 entries.

The November 27 audit covered the current campaign, five independent local
user chats (ORCA scans, structure editor/QE-PP, WFN provenance, legacy Daint
uenvs and fresh ELN setup), and the shared desktop rehearsal, release and
validation handoffs. Resumed turns were deduplicated. The older ORCA scan and
structure-editor material was already recorded. Some desktop chats were
available only through their handoffs. The installed developer skill matched
26 of 27 canonical files before the edit. The remaining file was the reviewed
Inventory/Stock guidance already present in the installed copy and local
commit `a340ef4`. This update incorporates that delta.

For the November18 chat handoff, start with
[setup/schema5 and deployment boundaries](topics/aiida-aiidalab-platform.md#november-1718-complete-setup-candidate-and-deployment-boundaries),
[production CP2K WFN discovery](topics/aiida-aiidalab-platform.md#november-18-production-cp2k-wfn-discovery-and-modern-core-policy),
the **unpublished** [native PythTB/Wannier pair](topics/aiida-aiidalab-platform.md#november-18-native-pythtb-mfh-wannier-and-stored-openbis-candidate)
and its [real openBIS review](topics/eln-openbis.md#november-18-native-pythtb-export-and-real-server-review).
The [other-chat handoffs](topics/aiida-aiidalab-platform.md#november-1518-other-chat-assistant-review-and-research-handoffs)
retain the assistant's dated scientific evidence, upstream merges and preserved
older research; the November28 correction records its subsequent publication.

Use this map when a fresh instance resumes a task. These are repository and
memory owners, not claims that every local checkout is current. The other
instance's November 4 inventory is preserved in the platform topic; the ORCA
instance's continuation is recorded separately there.

| Work | Repositories | Memory to read |
| --- | --- | --- |
| SIESTA, electronic analysis and native NEB | [Workbench](https://github.com/nanotech-empa/aiidalab-empa-siesta), [EMPA plugin fork](https://github.com/nanotech-empa/aiida_siesta_plugin), EMPA Setup and ALPS files | [Revisions and runtime](topics/aiida-aiidalab-platform.md#december-24-siesta-workbench-and-recovery), [NEB and restart](topics/aiida-aiidalab-platform.md#native-siesta-neb), [spin](topics/spin-polarized-systems.md#december-24-siesta-starting-moments-and-projections) |
| Shared conversational assistant and app integrations | [AiiDAlab AI assistant](https://github.com/nanotech-empa/aiidalab-ai-assistant), each host app's `assistant.json` and app-owned agent/workflow guides | [Platform: shared assistant](topics/aiida-aiidalab-platform.md#shared-ai-assistant-repository-and-openbis-migration-plan-november-13-2026), [ELN/openBIS assistant migration](topics/eln-openbis.md#shared-assistant-migration-audit-november-13-2026) |
| QE / BandUPpy unfolding | [Empa QE postprocess](https://github.com/nanotech-empa/aiidalab-empa-qe-postprocess), [backend](https://github.com/nanotech-empa/aiida-nanotech-empa), [BandUPpy](https://github.com/band-unfolding/banduppy) | [QE/BandUPpy](topics/qe-banduppy-unfolding.md) |
| CP2K unfolding and STM/SPM | [SPM](https://github.com/nanotech-empa/cp2k-spm-tools), backend, [Surfaces](https://github.com/nanotech-empa/aiidalab-empa-surfaces) | [Unfolding](topics/cp2k-unfolding-sparse-overlap.md), [SPM/skewed cells](topics/cp2k-spm-skew-cells.md) |
| CP2K molecular XPS / GAPW core holes | [Surfaces](https://github.com/nanotech-empa/aiidalab-empa-surfaces), [backend](https://github.com/nanotech-empa/aiida-nanotech-empa) | [Molecular XPS handoff](topics/aiida-aiidalab-platform.md#cp2k-molecular-xps-and-surfaces-handoff-november-2026), [removal-channel conventions](topics/spin-polarized-systems.md#cp2k-core-hole-spin-channels-november-2026) |
| PythTB, MFH and Wannier | [aiidalab-tb](https://github.com/nanotech-empa/aiidalab-tb) | [Platform: PythTB](topics/aiida-aiidalab-platform.md#pythtb-tight-binding-aiidalab-app) |
| Spin/Hubbard Hamiltonians and DMRG | [Model app](https://github.com/nanotech-empa/aiidalab-itensor-spectra), [ITensor backend](https://github.com/nanotech-empa/aiida-itensor-spin) | [ITensor/models](topics/itensor-spin-chains.md) |
| CDXML, structure editing and cubes | [Empa widgets](https://github.com/nanotech-empa/aiidalab-widgets-empa), [widgets-base](https://github.com/aiidalab/aiidalab-widgets-base), [cubehandler](https://github.com/nanotech-empa/cubehandler) | [Platform: CDXML](topics/aiida-aiidalab-platform.md#cdxml-importer-editor-and-pr-recovery-2026-10-09), [ELN/openBIS](topics/eln-openbis.md) |
| Surface/Nanoribbons finalization | Surfaces, [Nanoribbons](https://github.com/nanotech-empa/aiidalab-empa-nanoribbons) | [Current Empa handoff](topics/aiida-aiidalab-platform.md#november-4-empa-merge-and-release-continuation) |
| openBIS/ELN | [openBIS](https://github.com/nanotech-empa/aiidalab-openbis), [ELN](https://github.com/aiidalab/aiidalab-eln) | [ELN/openBIS exports and held stack](topics/eln-openbis.md#november-6-orca-whole-entry-export) |
| Deployment configuration and clean-instance installation | [Empa setup](https://github.com/nanotech-empa/aiidalab-empa-setup), [ALPS config](https://github.com/nanotech-empa/aiidalab-alps-files) | [Current complete setup candidate](topics/aiida-aiidalab-platform.md#november-1718-complete-setup-candidate-and-deployment-boundaries), [historical setup/readiness decisions](topics/aiida-aiidalab-platform.md#setup-readiness-and-localhost-acceptance-november-2026), [reusing installation procedures](../references/local-development-codes.md#reuse-maintained-installers) |
| ORCA, CASSCF/CASCI, correlation/optical spectra, Dyson/Kondo and QPU/simulator energies | [ORCA app](https://github.com/nanotech-empa/aiidalab-orca), its [agent index](https://github.com/nanotech-empa/aiidalab-orca/blob/main/docs/agents/README.md), app-owned chat/test guides | [GUI acceptance and noncontiguous CAS](topics/aiida-aiidalab-platform.md#november-710-orca-gui-acceptance-and-noncontiguous-cas), [CASSCF/spin boundaries](topics/spin-polarized-systems.md#november-710-casscf-weights-and-prepared-orbital-identity), [shared export](topics/eln-openbis.md#november-711-orca-casscf-and-correlation-export-continuation) |

For any new instance, compare its versions, actual imports and dirty sources
with these dated records. Qualify its AiiDA database, repository, broker,
authentication and external scratch separately from the Git source handoff.

## November 18 cross-chat synchronization audit

Before editing, all27 installed developer-skill files matched fetched canonical
main `ff7aa81cdf80e7d3d8466a9c303f7e627a17f035` exactly. The installed directory
is a file copy without Git; the separate source repository is Git-managed.
The old dirty source worktrees were preserved. This focused update starts from
that main on `docs/memory-modern-handoffs-20261118`.

Coverage is six accessible independent local conversations, including resumed
segments, plus their referenced private reports: the modern GUI/production/
PythTB campaign, coordination/registry work, scientific assistant, openBIS
continuation, ORCA scan proposal and older quantum-app research. Automatic
review threads/internal reasoning were excluded. This is not a claim of access
to every Mac/desktop chat. No raw transcripts, conversation databases or
credentials were copied into this repository; no chat was archived or deleted.

Existing topics now retain the latest implementations, exact source state,
real tests, supersessions and remaining actions. Reusable instructions cover
the core2.9.4 policy, imported-computer WFN fallback, platform-owned installers,
native export/packed payloads, cross-user lineage and source/installed skill
synchronization. Support references receive only generic diagnosis guidance;
their anonymized Slack corpus/watermark is unchanged. No new topic was needed.
Publication of this update remains separate from local preparation/installation;
verify its final remote/merge identity before relying on it from fresh chats.

## November 6 synchronization audit

The installed `aiida-aiidalab-dev` package matched published main `c678856`
byte-for-byte before this update. The new ORCA PDOS/export work and an older
October 25 XPS handoff were missing from that baseline and are now curated in
the existing platform/openBIS/spin topics. Older squash-policy, CP2K October
27/31 and November 3 spin-widget draft worktrees are already represented in
main; they were preserved rather than blindly reapplied. A pushed memory branch
is separate from merged main; verify its published head and installed hashes
before saying that a fresh installation will contain it. No new topic was needed.

## November 11 CP2K/XPS synchronization

Published main `7d474be` and the installed skill lacked the November 7–11 CP2K
molecular XPS work. This update adds the first accepted CoPc beta half-hole
state, local formic-acid controls, failed solver attempts, partial-result
semantics, and the reachable-but-paused monitoring recovery. It keeps the
current queued follow-ups and unpublished scientific feature code explicit.
Detailed evidence belongs in the existing platform/spin topics; no new topic
was created. A separate uncommitted ORCA/CASSCF memory draft was preserved in
its original checkout rather than republished as newly verified evidence.
The existing GUI-test tab-cleanup rule is carried into the shared instructions.
A pushed memory branch is distinct from merged main and from publication of
the scientific feature branches; recheck all three before a fresh installation.

## November 11 ORCA synchronization

The installed package matched merged main `a84449e` before this continuation,
including today's CP2K/XPS update. ORCA memory still stopped on November 6.
The preserved November 7 draft is now reconciled with later merges, CASSCF/
correlation/optical implementation, L00–L19 localhost GUI acceptance and the
two native noncontiguous-CAS pilots completed November 10. Mutable app PR/CI,
runtime and installed component hashes were rechecked November 11. PR70 stays
draft; no app merge, scientific job or daemon reload belongs to this update.

Skills and developer memory are packaged in the same **private** repository,
`nanotech-empa/aiida-aiidalab-dev`. Real output files and complete private audit
reports are not included. The original dirty draft checkout is preserved;
this focused branch starts from current main and retains the CP2K records.
Publication of this branch does not merge it into main or release the app.
Fresh installations must select the published branch until it is merged.

**Later November 11:** memory PR67 was squash-merged into main as `b2370e0`;
the branch-only installation caveat above is now historical. The shared
completed-test tab rule also applies to Surfaces/QE: their active campaign
handoff records cleanup of thirteen completed tabs while retaining active and
pending-review sessions. Browser-agent handoffs must carry this rule explicitly;
record reopening information first and preserve unrelated tabs/drafts.

## November 13 setup and testing-handoff reconciliation

Published main `8b5b4cb` lacked the November 5 selective-setup/Tigu-onboarding
work and the later November 11–13 localhost-installer decisions. The existing
platform topic now records both, with the setup/configuration PR heads rechecked
on November 13. They remain draft and unmerged. The active testing handoff keeps
their empty-container, localhost-only acceptance phase last; this memory update
does not authorize starting that phase or merging either application PR.

The August Daint known-host fix is historical: setup PR13 merged on November 1.
Its old instruction to open a PR is replaced by the current paired-draft and
fresh-instance acceptance follow-up. Installer implementation, Code registration
and real GUI execution remain separate qualification layers. No new topic was
needed, and unrelated dirty memory drafts were preserved.

## November 14 modern-campaign closure and synchronization

The existing Edge manual campaign is executed with recorded limits, not a
blanket scientific-convergence or release claim. Updated existing topics cover
canonical source completeness, preserved accepted ORCA/DMRG, Surfaces/NEB/PDOS/
cube corrections, complete Model/Hubbard and Nano cases, final hBN/BandUPpy,
integrated mode candidate, modern ELN/openBIS after immutable legacy publication,
and the official-release/review/setup-last boundaries.

The installed skill matched25 current-main files before this update; two local
request-driven GitHub triage edits were preserved for publication. Latest
canonical main was8151253, including PR68 tab cleanup, PR69 executable preflight,
PR70 assistant memory and PR71 setup handoff. Older dirty draft checkouts were
preserved; this update starts on a separate clean current-base worktree.

The final app source fingerprint is9b96a7a6; policy-only correction of inherited
widgets-base820 inclusion yields manifest51849a02 without runtime change. Exact
identities and scope are in the platform/QE topics. Fresh independent full rerun
and setup14/catalog13 remain later phases. No app source, package, service or
scientific operation belongs to this memory publication. A pushed branch is
distinct from merged main; publication status must be stated explicitly.

## November 16 setup/Tigu continuation

The existing platform and ITensor topics now record the current schema 4 draft
pair, 112/36 tests and exact-head CI, the reused native installers and unchanged
frozen Julia environment, and ten actual Tigu installation/module families with
two-rank MPI checks. The latest CPU-only CP2K 2026.2 requirement and unresolved
binary-library/glibc compatibility are explicit; no system glibc upgrade was
concluded or requested. No scientific job or fresh-container acceptance belongs
to these installation checks. The private administrator handoff is prepared,
not sent, and both application PRs remain draft/unmerged.

The historical Edge PASS remains dated November 14. The November 16 observed
runtime preflight fails with platform/source drift; do not turn that historical
receipt into a current acceptance claim. Older setup schemas/heads are preserved
as superseded snapshots, not recreated as another bootstrap. No new topic was
needed and unrelated dirty drafts remain preserved.

## Reading Memory Safely

1. Read this index and only the topic files relevant to the task.
2. Check each topic's `Last updated` and `Last verified` fields.
3. Re-verify mutable state before acting: PR status, branch heads, releases,
   installed versions, AiiDA code configuration, remote files, schedulers, and
   external services may have changed.
4. Treat statements marked `Hypothesis`, `Needs verification`, or `Open` as
   context rather than established fact.
5. Follow links to code, PRs, commits, and upstream documentation when exact
   behavior matters.

## Update Rules

- Curate; do not paste transcripts.
- Preserve decisions together with the reason they were made.
- Record failures when they explain a guard, design, test, or later decision.
- Separate verified facts, decisions, hypotheses, and open questions.
- Prefer repository URLs, PR links, commit hashes, versions, code labels, and
  AiiDA UUIDs.
- Never use a local AiiDA PK as durable evidence.
- Never store credentials, access tokens, private keys, or secrets.
- Mark obsolete material as `Superseded` and link to the replacement.
- Update all affected topics when work crosses repository or scientific-domain
  boundaries.
- Propose a new topic and obtain the AI user's approval before creating it.
- Work from the latest intended remote base on a focused `docs/memory-*`
  branch. Inspect dirty files and do not overwrite another chat's changes.
- Validate links and the packaged skill before publishing memory changes.

Use [SESSION_TEMPLATE.md](SESSION_TEMPLATE.md) when importing or closing a
session. Use [PORT_CHAT_PROMPT.md](PORT_CHAT_PROMPT.md) to bring durable context
from another chat into this memory.

## Session-Close Trigger

When the AI user says "we are done for today", "we continue tomorrow", or
otherwise explicitly closes a work session:

1. Review the work completed since the last memory update.
2. Update every affected existing topic.
3. Record tests, failures, decisions, superseded information, and open work.
4. Propose any necessary new category and wait for approval.
5. Show the memory diff and validate it.
6. Commit and push only when requested or already authorized.

A chat is safe to delete only after its durable information has been committed
and pushed to the shared repository, and preferably merged.
