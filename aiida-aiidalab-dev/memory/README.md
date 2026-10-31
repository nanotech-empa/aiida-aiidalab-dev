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
| [Spin-polarized systems](topics/spin-polarized-systems.md) | Cross-cutting spin behavior and validation for QE, BandUPpy, CP2K, SPM tools, and viewers |
| [ITensor spin chains and model Hamiltonians](topics/itensor-spin-chains.md) | Spin/Hubbard graph input, ED/DMRG validation, CPU scaling, checkpointed spectra, adaptive Daint allocation, and AiiDA provenance |

Categories are navigation aids, not ownership boundaries. A session may update
several topics. Put the detailed fact in its primary topic and add concise
cross-links from related topics.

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
