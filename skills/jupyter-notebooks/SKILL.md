---
name: jupyter-notebooks
description: Create, inspect and correct saved Jupyter notebooks for teaching, data analysis and computational exercises. Use for editable .ipynb files and cell-level corrections; leave execution to the student.
---

# Work on a student's notebook

Use the host's notebook file tools. A skill supplies guidance, not permission to run Python or simulations. This teaching workflow creates and corrects files; the student executes the cells in Jupyter.

Start with `notebook_workspace`. Prefer the returned default: `~/MyExercises` when that directory exists, otherwise the user's home. An explicit user destination overrides this default. Pass the returned workspace to later tools; never use an application source directory merely because the assistant's kernel started there. Existing subfolders can be selected as the workspace. Do not create `MyExercises` just because it is absent.

For an existing notebook, call `read_notebook` and inspect the relevant cells, saved errors, language and revision. Cell indices are zero-based. Follow cell pagination and `next_source_offset` to read a long cell completely before replacing its source. Saved outputs may come from an earlier version of the code; a saved error is not evidence of a fresh failure. Use `preview_notebook_data` for supported text datasets when column names or file contents matter. A truncated preview does not establish the full dataset's shape or statistics.

Use `create_notebook` for a new file and `edit_notebook` for targeted source corrections or appended cells. Both prepare the ordinary save review. Keep the latest revision, preserve the student's explanations and unaffected cells, and explain the reason for each material correction. Code edits clear cached outputs from the first changed code cell onward; the exact original is backed up. If the revision changed, read the file again and reconcile the student's changes rather than blindly retrying. The tools see saved files, not unsaved edits in an open editor.

After a confirmed save, read the result and return its exact `open_url` so the student can open the normal Jupyter editor. Distinguish a proposal awaiting save from a saved file. Say what was checked: notebook schema and Python syntax, not successful imports, execution or scientific correctness. IPython magic bodies and non-Python cells need their own language review. Leave Run All, simulations and package installation to the student; do not route them through an AiiDA or shell tool as a substitute.

# Make the exercise useful

Follow the requested level: hints, corrections, a scaffold with exercises, or a complete worked example. Keep the instructor's intended problem and notation. Explain the non-obvious mathematical or programming step rather than replacing an exercise with unrelated advanced machinery.

Separate the scientific objective, input data and units, adjustable parameters, numerical method, plots and interpretation. Use relative data paths, explicit random seeds for stochastic examples, and plots with labelled axes and units. Make expected array shapes, normalization and energy references clear. Include a small limiting-case or consistency check the student can run; do not invent its outcome. Label reference results, predictions and actual saved observations separately.

For ASE, ASETK, the course's scikit library, SOAP descriptors or LAMMPS, consult the [course library guide](references/course-libraries.md). For Monte Carlo or umbrella-sampling exercises, consult [sampling checks](references/sampling-exercises.md). These are decision guides, not claims that a package, executable or force field is installed.
