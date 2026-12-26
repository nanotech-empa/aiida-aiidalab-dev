# AiiDA/AiiDAlab skills

The [assistant catalog](catalog.json) lists separately installable packages for AiiDA, AiiDAlab, openBIS and QPU. See the [catalog contract](docs/assistant-skill-catalog.md) for discovery, use across providers and updates.

| EMPA package | Task |
| --- | --- |
| [Jupyter notebooks](skills/jupyter-notebooks/SKILL.md) | Create and correct course notebooks; students execute the cells |
| [AiiDA process results](skills/aiida-process-results/SKILL.md) | Resolve calculation state, stored outputs and provenance |
| [AiiDAlab app workflows](skills/aiidalab-app-workflows/SKILL.md) | Select the native app, editor, form or viewer |
| [openBIS records](skills/openbis-records/SKILL.md) | Identify samples, collections and datasets |
| [AiiDA ↔ openBIS transfer](skills/aiida-openbis-transfer/SKILL.md) | Export the selected result or restore a simulation archive |
| [AiiDAlab quantum workflows](skills/aiidalab-quantum-workflows/SKILL.md) | Connect an app calculation and its provenance to specialist Qiskit guidance |

Five external [Qiskit skills](https://github.com/Qiskit/skills) are referenced at a pinned upstream revision. Install an EMPA package from `skills/<id>`, including its catalog prerequisites for a composite workflow.

The [developer playbook](aiida-aiidalab-dev/SKILL.md) and [user support skill](aiidalab-user-support/SKILL.md) keep their original installation paths and specialist audiences.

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

Authenticate GitHub access for this private repository. From a revision containing
the catalog, install the transfer workflow and its prerequisites together:

```bash
python "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo nanotech-empa/aiida-aiidalab-dev \
  --path skills/aiida-openbis-transfer skills/aiida-process-results \
         skills/aiidalab-app-workflows skills/openbis-records
```

For a preview branch, pass `--ref` with the catalog commit. The existing developer
and support packages are available separately:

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
