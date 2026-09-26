# AiiDAlab QE PP

## Ownership and Interfaces

- Treat `aiidalab/aiidalab-qe-pp` as the AiiDAlab QE property plugin for Quantum ESPRESSO `pp.x` post-processing, analysis, and plotting.
- Use the `aiidalab-qe-pp` distribution and the `aiidalab_qe_pp` import package.
- Inspect the current `pyproject.toml` and host `aiidalab-qe` property API before changing compatibility or entry points.
- Keep the `aiidalab_qe.properties` entry point, settings UI, workflow inputs, result models, and viewers aligned.

## Workflows and External Codes

- Keep heavy post-processing in AiiDA workflows or calculations rather than viewer callbacks.
- Preserve provenance through the PP workchain and its generated data nodes.
- Treat PythonJob as a remote execution dependency: verify the configured Python executable, Python version, and required packages on the target computer.
- Treat Critic2 as a separately configured AiiDA code. Verify its calculation and parser entry points, executable, computer, and smoke test before relying on STM results.
- Do not copy example code labels, computer names, executable paths, or environment activation commands into reusable defaults.
- The `critic2` AiiDA calculation/parser entry points are distributed by
  `aiidalab-qe-pp`; the native Critic2 program is still a separate external
  installation. For the validated pinned build, data-directory requirement,
  registration, and the incomplete teaching-image assumption, read
  `local-development-codes.md`.

## Development Checks

- Test plugin discovery from the host `aiidalab-qe` app.
- Check settings serialization and validation before submission.
- Check `pp.x`, PythonJob, and Critic2 branches independently when only one backend is needed.
- Load completed outputs in result widgets; do not silently rerun post-processing during visualization.
- Validate cube, LDOS, STM, and wavefunction viewers with physically meaningful coordinates, units, and energy references.
- Check dependency pins narrowly, especially the declared PythonJob requirement, before changing the compatibility range.
- Error-message visibility timeouts are UI durations, not machine-performance
  calibration or calculation walltime. Preserve their existing values during a
  focused lifecycle fix; make any new configurable policy a separate decision.
  Own and cancel the pending callback when a message is replaced or its model
  closes, and avoid keeping the model alive through a timer closure.
