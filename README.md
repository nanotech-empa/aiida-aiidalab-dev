# AiiDA/AiiDAlab skills

This repository contains two complementary skills:

- [`aiida-aiidalab-dev`](aiida-aiidalab-dev/SKILL.md) for careful development.
- [`aiidalab-user-support`](aiidalab-user-support/SKILL.md) for safe,
  evidence-led end-user diagnosis and workflow guidance.

## Living memory

The packaged skill also contains a curated, cross-topic living memory under
[`aiida-aiidalab-dev/memory`](aiida-aiidalab-dev/memory/README.md). The skill
defines how work should be performed; the living memory records what was
decided, implemented, tested, superseded, and left open across development
sessions.

The memory is deliberately not a transcript archive. It uses durable links,
commit hashes, versions, and AiiDA UUIDs, and it must be checked against current
repository and runtime state before mutable facts are reused.

The support skill has separate anonymized memory under
[`aiidalab-user-support/memory`](aiidalab-user-support/memory/README.md). Its
initial import covers the complete `#aiidalab` history through 2026-08-18.

With the skill installed, `update live memory` triggers an initial import or an
incremental update of the current chat. `check live memory` activates read-only
memory context for a question.

## Install

Authenticate GitHub access for this private repository, then run:

```bash
python "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo nanotech-empa/aiida-aiidalab-dev \
  --path aiida-aiidalab-dev

python "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo nanotech-empa/aiida-aiidalab-dev \
  --path aiidalab-user-support
```

The skill is available to Codex on the next turn. Invoke it explicitly with
`$aiida-aiidalab-dev`, or let Codex select it automatically for matching work.

The installer creates an installed file copy, not a Git checkout. Keep a
separate source clone for edits and publication. To check synchronization,
fetch the intended source branch and compare its skill files with the installed
directory; missing `.git` in the installed copy is expected. Preserve unrelated
changes in existing clones and use a clean current-base worktree for a focused
update. Record whether an installed update comes from merged main or a local
unpublished draft before handing work to another chat.

## Validate

From the repository root, run:

```bash
python "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" aiida-aiidalab-dev
python "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" aiidalab-user-support
python aiida-aiidalab-dev/scripts/aiidalab_env_report.py
python aiida-aiidalab-dev/scripts/aiida_node_summary.py --help
python aiidalab-user-support/scripts/collect_diagnostics.py --help
```

Run the diagnostics with the same Python environment used by the AiiDAlab
instance being tested. The node-summary help check does not query the database;
the script contains no default node identifiers.
