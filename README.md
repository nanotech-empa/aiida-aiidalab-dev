# AiiDA/AiiDAlab development skill

Codex skill for careful development across the EMPA AiiDA/AiiDAlab ecosystem,
including Quantum ESPRESSO, aiidalab-qe-pp, CP2K SPM tools, scientific
post-processing, and Daint/ALPS.

## Install

Authenticate GitHub access for this private repository, then run:

```bash
python "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo nanotech-empa/aiida-aiidalab-dev \
  --path aiida-aiidalab-dev
```

The skill is available to Codex on the next turn. Invoke it explicitly with
`$aiida-aiidalab-dev`, or let Codex select it automatically for matching work.

## Validate

From the repository root, run:

```bash
python "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" aiida-aiidalab-dev
python aiida-aiidalab-dev/scripts/aiidalab_env_report.py
python aiida-aiidalab-dev/scripts/aiida_node_summary.py --help
```

Run the diagnostics with the same Python environment used by the AiiDAlab
instance being tested. The node-summary help check does not query the database;
the script contains no default node identifiers.
