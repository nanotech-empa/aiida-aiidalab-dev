---
name: aiida-aiidalab-dev
description: Operational playbook for careful AiiDA, AiiDAlab, Quantum ESPRESSO, CP2K, cp2k-spm-tools, BandUPpy, Daint/ALPS, and EMPA app development. Use when Codex is asked to inspect, patch, test, install, submit, debug, or prepare PRs for AiiDA/AiiDAlab projects, scientific post-processing workflows, HPC wrappers/codes, or notebook/app tooling in this ecosystem.
---

# AiiDA/AiiDAlab Development

Use this skill as the shared operating procedure for EMPA AiiDA and AiiDAlab work. Treat it as guardrails, not as a substitute for reading the current code and checking the actual environment.

## Core Rules

- Work in the real AiiDAlab environment when the user asks for instance testing. Do not create a separate virtualenv unless explicitly requested.
- Inspect the current environment before installing or changing packages: Python executable/version, AiiDA, AiiDAlab, ipywidgets, relevant package paths, and `pip check`.
- Protect scientific meaning. Before patching FFTs, extrapolation, coordinate transforms, periodic-boundary handling, pseudopotential/input generation, provenance semantics, HPC wrappers, or anything affecting physical results, explain the diagnosis and ask the user whether the change makes scientific sense.
- Distinguish defensive software guards from physical validity. A guard that prevents a crash must not hide a physically invalid input; warnings should say what scientific assumption may be violated.
- Never modify, rewrite, migrate, or delete existing AiiDA nodes. New work should add new nodes with proper provenance.
- Prefer UUIDs over PKs in persistent documentation, PR descriptions, and saved config. PKs are local convenience identifiers only.
- Keep PRs small and reviewable. Split unrelated app, workflow, visualization, dependency, and HPC setup changes.
- For PR descriptions and public comments, do not cite local PKs as durable evidence. Use environment versions, smoke-test commands, code paths, and qualitative test notes.
- Watch dirty worktrees. Never revert user changes or unrelated generated files.

## Reference Routing

Read only the reference needed for the current task:

- AiiDA/AiiDAlab apps, dependency installs, notebooks, widgets, and provenance: `references/aiida-aiidalab-workflow.md`.
- Scientific code and physical-validity checks: `references/scientific-code-safety.md`.
- CP2K STM/STS, skewed cells, cubes, and visualization assumptions: `references/cp2k-spm-tools.md`.
- Daint/ALPS codes, wrappers, uenvs, and scheduler cleanup: `references/daint-alps.md`.
- GitHub branches, draft PRs, comments, reviewers, and CI: `references/github-prs.md`.

## Useful Scripts

- `scripts/aiidalab_env_report.py`: report the active Python/package environment and run `pip check`.
- `scripts/aiida_node_summary.py`: summarize AiiDA nodes by PK/UUID without changing them.

Run scripts with the same Python/environment that the user wants to test. If a script fails because the active environment is not loaded, inspect the failure before changing packages.
