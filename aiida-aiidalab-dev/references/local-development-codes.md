# Localhost Codes for EMPA Development

Use this reference to configure small, fast tests inside the current AiiDAlab
container. These codes are separate from the codes configured on Daint/ALPS.
For Daint, use `aiidalab-empa-setup` and `aiidalab-alps-files`; see
`references/daint-alps.md`.

HRSTM is deliberately out of scope here. Add it only after its local runtime,
wrapper, architecture requirements, and smoke test have been reviewed.

## Compatibility Gate

The empty-image bootstrap below was validated on 2026-08-14/15 with Python
3.12.11, `aiida-core` 2.9.0, and a Linux `aarch64` Ubuntu 24.04 AiiDAlab
container. It is evidence,
not a promise that paths or commands will remain identical.

Before applying this recipe in a new instance:

```console
python --version
verdi --version
verdi status
pip check
uname -m
verdi computer show localhost
verdi code create core.code.installed --help
```

### GitHub access on a new image

Install GitHub CLI before release, PR, private-skill, or living-memory work:

```console
mamba install -y -n base -c conda-forge gh
gh auth login
gh auth status
```

Choose GitHub.com and HTTPS. Do not start commits, pushes, release tags, or
private skill updates until the user completes login and `gh auth status`
succeeds. Never print, document, or commit the stored token.

- On AiiDA 2.9 the process-control entry points are `core.rabbitmq` and
  `core.zeromq`. An older profile containing the bare value `rabbitmq` fails
  before the daemon starts. After inspecting the profile, migrate that stale
  value with `verdi profile configure-broker core.zeromq --non-interactive
  --force <profile>`, restart the daemon, and re-run `verdi status`. Do not
  rewrite a profile whose broker is already healthy.
- Treat `aarch64`/ARM64 and `x86_64`/Intel-AMD containers as different native
  environments. Never copy a compiled Bader, CP2K, MPI, or other native binary
  between them. Check the compiler target and linked libraries before use.
- Absolute executable paths are container-local observations. Resolve every
  executable again with `command -v`; do not assume `/opt/conda/bin`,
  `/home/jovyan/.local/bin`, or `/usr/bin` wins on a new image.
- Do not compile CP2K merely because an old path is absent. First inspect the
  image for `cp2k.psmp` or another intended CP2K executable. If the image truly
  lacks CP2K, stop and decide whether the image or code configuration is wrong
  before starting a toolchain build.

If `verdi computer show localhost` fails, configure the computer before any
codes. On AiiDA 2.8 the relevant interface is:

```console
verdi computer setup --help
verdi computer configure core.local --help
```

Use label and hostname `localhost`, transport `core.local`, scheduler
`core.direct`, and a writable work directory such as
`/home/jovyan/aiida_run`. Set the default processes per machine to the
container's actual CPU budget, not blindly to the host's core count. Then run
`verdi computer configure core.local localhost` and `verdi computer test
localhost`. These command forms were also validated on AiiDA 2.9.

### Empty Ubuntu Noble ARM64 image: packaged CP2K fallback

The tested Ubuntu Noble ARM64 image had no `cp2k` package candidate, and conda-forge did not provide an ARM64 CP2K executable. The validated no-root fallback used the official signed Debian Bookworm ARM64 `cp2k=2023.1-2` and `cp2k-data=2023.1-2` packages plus their dependency closure, extracted under `/home/jovyan/opt/cp2k-2023.1-debian-arm64`. CP2K was not compiled.

Use a temporary user-owned APT state, the official `debian-archive-keyring`, Bookworm main and security sources restricted to `arch=arm64` and `signed-by` that keyring, and `apt-get` with `Debug::NoLocking=1`, explicit temporary state/cache/config paths, `--download-only`, and `--no-install-recommends`. Extract every downloaded package with `dpkg-deb -x` into a new prefix. Never overlay an uninspected prefix or mix architectures.

Raw extraction does not run `update-alternatives`. Confirm the ELF architecture, clean `ldd` output, `usr/bin/mpirun.openmpi`, and `usr/share/cp2k/dftd3.dat`. Add the prefix-local link `usr/bin/mpirun -> mpirun.openmpi`. Set `CP2K_DATA_DIR` to the directory that actually contains `dftd3.dat` (`.../usr/share/cp2k` here), not an assumed `.../data` subdirectory. The validated code prepend was:

```sh
export VECLIB_MAXIMUM_THREADS=1
export OPAL_PREFIX=/home/jovyan/opt/cp2k-2023.1-debian-arm64/usr
export PATH=/home/jovyan/opt/cp2k-2023.1-debian-arm64/usr/bin:/home/jovyan/.local/bin:/opt/conda/bin:/usr/bin:/bin
export LD_LIBRARY_PATH=/home/jovyan/opt/cp2k-2023.1-debian-arm64/usr/lib/aarch64-linux-gnu:/opt/conda/lib:${LD_LIBRARY_PATH:-}
export CP2K_DATA_DIR=/home/jovyan/opt/cp2k-2023.1-debian-arm64/usr/share/cp2k
```

Do not add the extracted Debian `lib/aarch64-linux-gnu` directory to
`LD_LIBRARY_PATH`: its glibc can shadow the Ubuntu Noble host glibc required
by `/bin/bash`, producing `GLIBC_2.38 not found` and a segmentation fault.
Expose only required non-glibc libraries through the safe
`usr/lib/aarch64-linux-gnu` directory.

Run both `cp2k.psmp --version` and a two-rank `mpi4py` or CP2K launch before
a workflow. A relocated PMIx package can print a harmless missing compiled-in
help-file diagnostic; accept it only when every requested rank completes.
Prefer image-build-time package installation where available.

## Localhost Is Not Daint

| Concern | Local development | Daint/ALPS integration |
| --- | --- | --- |
| AiiDA computer | `localhost` | `daint.alps` |
| Executable location | Inside the AiiDAlab container | `/users/...` wrapper or `/user-environment/...` executable |
| Runtime | Container packages and libraries | uenv, Slurm, remote modules, and wrappers |
| Configuration owner | This local, profile-specific setup | `aiidalab-empa-setup` plus `aiidalab-alps-files` |
| Intended use | Small smoke tests and rapid development | Real remote integration and production-scale tests |

The same CalcJob plugin name on both computers does not make the two codes
interchangeable. Never point a localhost code at a Daint wrapper, never copy a
Daint prepend script into a local code, and never treat a local pass as a Daint
runtime validation.

## Preview Source Baseline

For the Surfaces 2.0.0a0 preview, keep the Python sources aligned with the
published integration stack:

- `aiida-nanotech-empa` commit
  `45c4307a9db39ac5debc7a2b87f0ad869a425c17`;
- `cp2k-spm-tools` commit
  `8bb2a13fd73af12c7ee5ec1eb688a3b07ed89276`;
- `aiidalab-empa-surfaces` tag `v2.0.0a0` at
  `46d674f6364b8d0848afa1e51ec64da1c62ed915`;
- `aiidalab-alps-files` commit
  `fadab8cb92fe947b0fd8aa473cb5aaf909073983` for the vendored Bader source
  and the PPAFM wrapper.

Installing the Surfaces tag pulls `aiida-nanotech-empa` and `cubehandler`, but
it does not itself install the preview `cp2k-spm-tools` checkout or PPAFM.
Install the exact SPM commit in the real AiiDAlab environment before registering
its commands:

```console
git clone https://github.com/nanotech-empa/cp2k-spm-tools.git /home/jovyan/opt/cp2k-spm-tools-surfaces-v2-preview
git -C /home/jovyan/opt/cp2k-spm-tools-surfaces-v2-preview checkout --detach 8bb2a13fd73af12c7ee5ec1eb688a3b07ed89276
python -m pip install --user -e /home/jovyan/opt/cp2k-spm-tools-surfaces-v2-preview
python -m pip install --user 'ppafm==0.4.0'
verdi daemon restart
pip check
```

If the target directory already exists, inspect its remote, status, and HEAD;
do not clone over it or discard user changes. For an integration worktree, an
editable install is intentional. For a reproducible non-editable environment,
install from the exact commit URL instead.

Resolve and record the resulting commands:

```console
command -v cp2k.psmp
command -v cp2k-stm-sts-wfn
command -v cp2k-overlap-from-wfns
command -v cp2k-overlap-to-sparse-npz
command -v cp2k-unfold-wfn-sparse
command -v cp2k-unfold-wfn-sparse-mpi
command -v cubehandler
command -v ppafm-generate-ljff
command -v ppafm-generate-elff
command -v ppafm-relaxed-scan
command -v ppafm-plot-results
```

Copy `run_ppafm.sh` from the pinned `aiidalab-alps-files` checkout to a stable
local path such as `/home/jovyan/opt/bin/run_ppafm.sh`, make it executable, and
run `bash -n` on it. The wrapper calls all four PPAFM commands listed above, so
all four must resolve in the CalcJob runtime environment.

### Bader, only when Bader testing is needed

First look for an existing compatible Bader 1.05 executable. Compilation is
needed only when none exists. The pinned `aiidalab-alps-files` commit vendors
the reviewed source in `bader_src/`; use that source rather than downloading an
untracked binary.

Before compiling, compare the container and compiler targets:

```console
uname -m
command -v gfortran
gfortran -dumpmachine
```

An `aarch64` container needs an `aarch64`-targeting compiler; an `x86_64`
container needs an `x86_64`-targeting compiler. The 2026-08-14 ARM64 instance
used `aarch64-conda-linux-gnu-gfortran`, but that compiler name must not be
copied to an Intel/AMD container. Build the vendored source with its
`makefile.lnx_ifort` while overriding `FC` with the verified native compiler,
then inspect the resulting binary with `ldd`. The binary should link only to
libraries available in the same container.

Do not overwrite an existing source directory or binary. Use a fresh target or
inspect the existing build first. The established ARM64 instance kept its
source and executable at `/home/jovyan/opt/bader_src/bader`.

## Code Matrix

Create only the codes needed by the features under test.

| Local label | CalcJob plugin | Executable | When needed |
| --- | --- | --- | --- |
| `cp2k@localhost` | `cp2k` | Resolved CP2K executable, observed as `/usr/bin/cp2k.psmp` | All local CP2K workflows |
| `stm@localhost` | `nanotech_empa.stm` | `cp2k-stm-sts-wfn` | STM/STS workflow |
| `overlap@localhost` | `nanotech_empa.overlap` | `cp2k-overlap-from-wfns` | PDOS overlap when `do_overlap=True` |
| `sparse_overlap@localhost` | `nanotech_empa.sparse_overlap` | `cp2k-overlap-to-sparse-npz` | SCF post-processing when `retrieve_sparse_overlap=True` |
| `cp2k_unfolding@localhost` | `nanotech_empa.cp2k_unfolding` | `cp2k-unfold-wfn-sparse-mpi` for the reconstructed alpha | CP2K unfolding when `compute_unfolding=True`; SCF enables MPI when `nproc > 1` |
| `bader@localhost` | `nanotech_empa.bader` | Compatible Bader 1.05 binary | Bader analysis when `compute_bader_charges=True` |
| `ppafm@localhost` | `nanotech_empa.afm` | Local `run_ppafm.sh` wrapper | AFM workflow |
| `cubehandler@localhost` | `nanotech_empa.cubehandler` | `cubehandler` | Optional cube processing in orbitals, geometry optimization, and fragment separation |

The sparse-overlap code is not obsolete in the preview branch: the SCF
workflow requires it when `retrieve_sparse_overlap=True`. Unfolding uses its own
code and its own `compute_unfolding` gate. Bader is similarly conditional.

## Register Codes on a Fresh Profile

First inspect existing labels. Never delete or silently replace a code just to
make this recipe pass:

```console
verdi code list -A -a
verdi plugin list aiida.calculations
```

The following form was verified against the AiiDA 2.8 CLI. Substitute the
absolute paths returned by `command -v`. On a genuinely fresh profile, use the
simple labels below. If a conflicting code already exists, inspect it and use
an explicit preview suffix instead of destroying provenance-relevant setup.

```console
verdi code create core.code.installed --non-interactive \
  --label cp2k --computer localhost \
  --filepath-executable /absolute/path/to/cp2k.psmp \
  --default-calc-job-plugin cp2k \
  --prepend-text 'export VECLIB_MAXIMUM_THREADS=1'

verdi code create core.code.installed --non-interactive \
  --label stm --computer localhost \
  --filepath-executable /absolute/path/to/cp2k-stm-sts-wfn \
  --default-calc-job-plugin nanotech_empa.stm

verdi code create core.code.installed --non-interactive \
  --label overlap --computer localhost \
  --filepath-executable /absolute/path/to/cp2k-overlap-from-wfns \
  --default-calc-job-plugin nanotech_empa.overlap

verdi code create core.code.installed --non-interactive \
  --label sparse_overlap --computer localhost \
  --filepath-executable /absolute/path/to/cp2k-overlap-to-sparse-npz \
  --default-calc-job-plugin nanotech_empa.sparse_overlap \
  --no-with-mpi

verdi code create core.code.installed --non-interactive \
  --label cp2k_unfolding --computer localhost \
  --filepath-executable /absolute/path/to/cp2k-unfold-wfn-sparse-mpi \
  --default-calc-job-plugin nanotech_empa.cp2k_unfolding

verdi code create core.code.installed --non-interactive \
  --label bader --computer localhost \
  --filepath-executable /absolute/path/to/bader \
  --default-calc-job-plugin nanotech_empa.bader \
  --no-with-mpi

verdi code create core.code.installed --non-interactive \
  --label ppafm --computer localhost \
  --filepath-executable /absolute/path/to/run_ppafm.sh \
  --default-calc-job-plugin nanotech_empa.afm \
  --no-with-mpi

verdi code create core.code.installed --non-interactive \
  --label cubehandler --computer localhost \
  --filepath-executable /absolute/path/to/cubehandler \
  --default-calc-job-plugin nanotech_empa.cubehandler \
  --no-with-mpi
```

Leave `--with-mpi` unspecified for CP2K, STM, overlap, and the MPI-capable
unfolding command so the workflow/plugin decides. The reconstructed SCF
workflow enables unfolding MPI when `nproc > 1`; registering the serial
command and forcing `--no-with-mpi` breaks that path. Sparse conversion,
Bader, PPAFM, and cubehandler remain explicitly non-MPI.

## Validate Without Changing Tests

```console
verdi daemon restart
verdi code test cp2k@localhost
verdi code test stm@localhost
verdi code test overlap@localhost
verdi code test sparse_overlap@localhost
verdi code test cp2k_unfolding@localhost
verdi code test bader@localhost
verdi code test ppafm@localhost
verdi code test cubehandler@localhost
pip check
```

Run only the `verdi code test` commands for codes that were created. These
checks prove that AiiDA can see the executable; they do not prove scientific or
workflow correctness. Follow with the smallest real localhost calculation for
each feature under development, then test the Daint code separately when remote
behavior matters. Do not change, skip, or weaken repository tests to fit this
experimental installation.

Record at least Python, AiiDA, architecture, exact source commits, executable
paths, `verdi code show` output, and smoke-test results. Do not record local PKs
as durable identifiers.

## Observed 2026-08-17 Reconstruction

The fresh Ubuntu 24.04 ARM64 image used Python 3.12.11, AiiDA 2.9.0,
AiiDAlab 26.6.0, and ipywidgets 8.1.8. All eight non-HRSTM labels passed
`verdi code test`; `pip check` was clean. CP2K 2023.1 reported its version,
and a two-rank `mpi4py` launch printed ranks 0 and 1. This validated executable
and MPI availability, not scientific workflow results.

The pinned Bader 1.05 source was compiled with conda-forge
`aarch64-conda-linux-gnu-gfortran`; PPAFM 0.4.0 built successfully.
`CP2K_DATA_DIR` pointed directly to
`/home/jovyan/opt/cp2k-2023.1-debian-arm64/usr/share/cp2k`, which contains
`dftd3.dat`. GitHub CLI 2.97.0 was installed with mamba and the user selected
GitHub.com plus HTTPS during `gh auth login`.
