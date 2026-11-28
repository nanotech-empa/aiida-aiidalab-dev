# Localhost Codes for EMPA Development

Use this reference to configure small, fast tests inside the current AiiDAlab
container. These codes are separate from the codes configured on Daint/ALPS.
For Daint, use `aiidalab-empa-setup` and `aiidalab-alps-files`; see
`references/daint-alps.md`.

HRSTM is deliberately out of scope here. Add it only after its local runtime,
wrapper, architecture requirements, and smoke test have been reviewed.

## Reuse maintained installers

Before reconstructing an environment, read the dated
[setup/Tigu handoff](../memory/topics/aiida-aiidalab-platform.md#november-1718-complete-setup-candidate-and-deployment-boundaries)
and inspect the maintained [catalog installation guide](https://github.com/nanotech-empa/aiidalab-alps-files/blob/3e6185f58c0ccb8232ce25ef9c19e4fe2c01c0bc/docs/runtime-installation.md).
The historical commands below remain evidence for their stated platforms and
versions; they are not instructions to downgrade a newer agreed deployment.

The existing catalog owns `install-local-runtime.py`,
`prepare-itensor-runtime.py`, per-family artifact/source locks and the Tigu
module entry point. The setup app owns selection, inspection and registration.
Use these same recipes for user and administrator deployments instead of a
parallel installer or copying old binary prefixes. The paired PRs remain
draft/unmerged; check current heads and qualification before using them.

- Reuse completed matching installations. Preserve unknown or failed prefixes;
  distinguish their evidence from successful module receipts.
- Adapt native artifacts, MPI/compiler libraries and data paths to the actual
  architecture/OS. A valid resolver plan or `pip check` does not establish ELF
  or glibc compatibility. A newer-library error alone does not establish that
  the host glibc must be upgraded; first check the selected package/build route.
- Retain Block2's standard prefix/launcher ownership and the committed Julia
  Project/Manifest. An x86_64 dependency closure can differ from ARM64 without
  changing the selected scientific source or reconstructing its environment.
- Match the executable variant to the Code: a single-process OpenMP `ssmp` CP2K binary is not
  a substitute for `psmp` in an MPI-enabled Code. If a source build is needed,
  use the selected release's own build tooling and explicit accelerator choices.
- Keep installation/import checks, module/MPI infrastructure checks, AiiDA
  registration and real GUI/scientific execution as separate verdicts. Reuse of
  an existing module proves no fresh install; a version/import probe proves no
  scientific calculation.

### Current platform responsibilities

- Mac localhost here means **Linux aarch64 inside Docker**, not macOS binaries.
  QE 7.5 executables/registrations belong to the official QE app. Setup should
  recognize compatible existing Codes and guide installation of that app when
  missing, rather than offering to hide them or introducing a duplicate QE
  installer. Use its supported explicit Computer option where required.
- For a native Localhost recipe, detect the Linux container's architecture
  and select its own artifact and dependency lock. An app/bootstrap that
  runs on x86_64 does not qualify an ARM64 scientific runtime for that host.
  Maintain separate installation and registration evidence for both targets.
- For the optional ChatGPT/Codex provider, use the shared EMPA Setup option
  `scripts/install-empa-apps.py --with-codex`. Keep the complete official
  platform package together, including `codex-code-mode-host` alongside
  the resolved executable. A reported version or successful sign-in can
  coexist with missing app tools. Initialize the app-server in empty
  temporary state to verify startup; verify a real tool call separately.
  Each user signs in with their own account. API providers use their own keys.
- Keep PythonJob where the actual QE-PP dependency requires it, with a compatible
  Python Code on each supported Computer. Native PythTB execution is a separate
  CalcJob contract, not PythonJob. PythTB targets localhost/Tigu, not Daint;
  Gaussian is Tigu-only and ORCA is excluded from Daint.
- Tigu's tested personal Lmod stack does not prove an administrator Spack
  deployment or availability to another user. Separate reproducible recipes,
  final shared prefixes/module permissions and per-user SSH/account/scratch/
  AiiDA registration. Preserve licensed archive requirements.
- Prefer existing Daint uenvs; additional images may be shared through a registry
  or group-accessible repository with the required permissions. Image access
  and each user's writable Model/Julia engine/depot are different concerns.
- For a Jupyter-launched native BandUPpy worker, isolate plotting environment
  variables during install checks, import probes and Code execution. The
  maintained worker selects `MPLBACKEND=Agg`; notebook plotting stays unchanged.
- Parse a remote JSON manifest from stdout only, preserving SSH/proxy stderr as
  diagnostics even on success. Validate protocol and artifact identity; do not
  make malformed JSON acceptable by discarding arbitrary text around it.
- Native version banners can differ from official source tags. For Critic2 tag
  1.6 the verified build prints development 1.4.339; verify the pinned recipe,
  data smoke and executable receipt rather than inventing a banner version.
- A pip-installed backend need not be a Git checkout. Source-capsule preparation
  must obtain and verify the selected commit independently of `find_spec()`;
  retain committed Julia Project/Manifest and worker identities.

## ORCA and Open MPI numeric-type support

For licensed ORCA binaries, match the Open MPI version named by the
distribution. The local Linux ARM64 ORCA 6.1.1 package uses Open MPI 4.1.8.
**Do not configure MPI with `--disable-mpi-fortran`.** Build with native C,
C++ and Fortran compilers and explicit `--enable-mpi-fortran`, even though
ORCA itself is supplied as an executable and the affected caller may be C++.

ORCA calls `MPI_Type_match_size`, which Open MPI resolves through Fortran
numeric datatypes. Missing support can raise `MPI_ERR_ARG` during parallel
integral startup. A small HF water test passed with the original inadequate
build; 8-process PBE0/def2-SVP pentacene exposed the failure before SCF.
See the [Open MPI reference](https://docs.open-mpi.org/en/main/man-openmpi/man3/MPI_Type_match_size.3.html).

Before accepting an installation:

1. Check the native architecture and compiler targets. Keep Conda build flags
   out of a system-toolchain build; do not replace the AiiDA/Python environment.
2. Inspect `ompi_info` for enabled Fortran support. Compile and run a C probe
   for integer4/integer8, real4/real8 and complex8/complex16 type matching on
   every intended rank. A version string or a C `MPI_DOUBLE` check alone is
   insufficient.
3. Use `ldd` to confirm that `orca_startup_mpi` and `mpirun` resolve the same
   matching runtime. Set BLAS/OpenMP threads explicitly and let ORCA launch
   workers via `%pal`; AiiDA's calculation uses `withmpi=False`.
4. Submit serial and parallel PBE0/def2-SVP RIJCOSX water checks through the
   app's submission service and daemon, with caching disabled. Require normal
   termination, actual process counts, raw/parsed energy agreement, preserved
   wavefunctions and serial/parallel energies within 1e-7 Hartree. This tests
   the installation, not convergence of a scientific protocol.
5. For multireference work, also validate a representative parallel CASCI job.
   Docker's default 64 MiB `/dev/shm` can fail even with ample RAM and disk;
   numeric-type and SCF probes do not exercise shared CI windows. Configure
   sufficient container shared memory or set Open MPI 4.1's
   `OMPI_MCA_osc_sm_backing_directory` to a writable local filesystem with
   adequate capacity. The tested localhost code uses its local CalcJob work
   directory. Do not apply that choice blindly to network-mounted HPC scratch.
6. Validate a new runtime/code identity before promoting it. Preserve the old
   code, its environment and failed AiiDA nodes; hide/label it as retired
   rather than overwriting its executable or changing scientific attributes.

The app repository provides a
[build and validation guide](https://github.com/nanotech-empa/aiidalab-orca/blob/275d2c21bafb3ed467e73c0337d62c42e3040b1d/docs/local-orca-mpi.md),
`scripts/check_orca_mpi.c` and `scripts/validate_orca_installation.py`.
The [October 18 evidence](../memory/topics/aiida-aiidalab-platform.md#october-18-repaired-local-mpi-and-first-pentacene-scf)
records the initial correction. The [pentacene continuation](../memory/topics/aiida-aiidalab-platform.md#october-18-pentacene-casci-dyson-and-maps) records the later shared-memory repair, current code identity and successful spectroscopy pipeline.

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

## QE App Support Codes on Localhost

This additional localhost stack was validated on 2026-09-23 in the real Linux
`aarch64` AiiDAlab container with Python 3.12.11, AiiDA 2.9.0,
`aiida-quantumespresso` 5.0.0, NumPy 2.5.2, and a healthy RabbitMQ-backed
daemon. Re-resolve every path and package on a new image.

### Quantum ESPRESSO 7.4

The QE app setup provided the complete QE 7.4 conda environment at
`/home/jovyan/.conda/envs/quantum-espresso-7.4`. Local codes such as
`pw-7.4@localhost`, `projwfc-7.4@localhost`, `dos-7.4@localhost`,
`pp-7.4@localhost`, and `pw2wannier90-7.4@localhost` point to the matching
`*.x` executable and use this prepend:

```sh
eval "$(conda shell.posix hook)"
conda activate /home/jovyan/.conda/envs/quantum-espresso-7.4
export OMP_NUM_THREADS=1
```

Keep all steps of a QE workflow on compatible local executables. A code selected
accidentally on Daint cannot run merely because the parent workflow was
submitted from the local app.

### Shared native prefix for Wannier90, SKEAF, and Critic2

A dedicated architecture-native prefix kept the compiled support codes and
their MPI runtime together:

```console
LOCAL_CODES_PREFIX=/home/jovyan/opt/local-codes
mamba create -y -p "${LOCAL_CODES_PREFIX}" -c conda-forge \
  wannier90=4.0.1 skeaf=1.3.0 cmake make \
  gcc_linux-aarch64 gfortran_linux-aarch64
```

Those compiler package names are specific to the validated ARM64 container.
Check `uname -m` and select the native conda-forge compiler packages on a
different architecture. Do not copy this prefix or its binaries between ARM64
and x86_64.

Conda-forge `wannier90=4.0.1` links to the prefix-local OpenMPI libraries.
An absolute executable path alone is therefore insufficient for a reliable
AiiDA MPI launch. Register the MPI code with the matching environment activated:

```console
verdi code create core.code.installed --non-interactive \
  --label wannier90-4.0.1 --computer localhost \
  --filepath-executable /home/jovyan/opt/local-codes/bin/wannier90.x \
  --default-calc-job-plugin wannier90.wannier90 \
  --prepend-text 'eval "$(conda shell.posix hook)"
conda activate /home/jovyan/opt/local-codes
export OMP_NUM_THREADS=1' \
  --with-mpi
```

Verify with `ldd` that `wannier90.x` resolves `libmpi`, `liblapack`, and
the Fortran runtime from the same prefix. A prior
`wannier90-4.0.1-nompi@localhost` registration without environment activation
is retained only as historical local state and must not be selected for the
validated QE-app path.

The conda-forge SKEAF package supplies the native executable that the
`aiida-skeaf` Python package does not bundle. The latter supplies the
`wan2skeaf` console command and AiiDA plugins:

```console
verdi code create core.code.installed --non-interactive \
  --label skeaf_v1p3p0_r149 --computer localhost \
  --filepath-executable /home/jovyan/opt/local-codes/bin/skeaf \
  --default-calc-job-plugin skeaf.skeaf --no-with-mpi

verdi code create core.code.installed --non-interactive \
  --label wan2skeaf --computer localhost \
  --filepath-executable /home/jovyan/.local/bin/wan2skeaf \
  --default-calc-job-plugin skeaf.wan2skeaf --no-with-mpi
```

### Critic2 1.2.2

Critic2 is a native executable, while its `critic2` calculation and parser
entry points are provided by `aiidalab-qe-pp`; there is no separate installed
`aiida-critic2` distribution in this stack.

Build the official tag `1.2`, commit
`9731d53`, into the same native prefix. The tag identifies itself at runtime
as Critic2 1.2.2. Use `cmake --install`, not a copied build-tree binary, so
`share/critic2` is installed and the executable can find its atomic-density,
CIF, and library data without an ad hoc `CRITIC_HOME`:

```console
CRITIC2_WORK=$(mktemp -d /tmp/critic2-build.XXXXXX)
git clone --depth 1 --branch 1.2 \
  https://github.com/aoterodelaroza/critic2.git "${CRITIC2_WORK}/src"

cmake -S "${CRITIC2_WORK}/src" -B "${CRITIC2_WORK}/build" \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=/home/jovyan/opt/local-codes \
  -DCMAKE_C_COMPILER=/home/jovyan/opt/local-codes/bin/aarch64-conda-linux-gnu-gcc \
  -DCMAKE_Fortran_COMPILER=/home/jovyan/opt/local-codes/bin/aarch64-conda-linux-gnu-gfortran
cmake --build "${CRITIC2_WORK}/build" --parallel
cmake --install "${CRITIC2_WORK}/build"
```

Resolve the compiler paths again on non-ARM64 images. The validated build used
Release mode, external BLAS/LAPACK, and OpenMP. Confirm both the program and its
data installation before registration:

```console
/home/jovyan/opt/local-codes/bin/critic2 --version
ldd /home/jovyan/opt/local-codes/bin/critic2
```

The version output must report 1.2.2, show
`/home/jovyan/opt/local-codes/share/critic2` as the compiled and found data
directory, and `ldd` must contain no `not found` entry. Register Critic2 as
non-MPI; its parallelism is OpenMP:

```console
verdi code create core.code.installed --non-interactive \
  --label critic2-1.2.2 --computer localhost \
  --filepath-executable /home/jovyan/opt/local-codes/bin/critic2 \
  --default-calc-job-plugin critic2 --no-with-mpi
```

Do not treat the teaching image as a Critic2 installation recipe. At
`nanotech-empa/aiidalab-for-teaching` commit
`4e3a6169e8c656d87a38a04a4b881b7956281822`, its startup configuration
registers `/usr/local/bin/critic2`, but its Dockerfile does not build or copy a
Critic2 executable. Code registration never installs the external program.

### Phonopy and PythonJob

The QE vibroscopy and PythonJob tests used these non-MPI registrations:

| Local label | CalcJob plugin | Executable |
| --- | --- | --- |
| `phonopy-3.5.1@localhost` | `phonopy.phonopy` | `/home/jovyan/.local/bin/phonopy` |
| `python-3.12@localhost` | `pythonjob.pythonjob` | `/opt/conda/bin/python` |

Resolve the commands in the active environment instead of copying these paths
blindly.

### Validation boundary

The following code checks all passed on 2026-09-23:

```console
verdi code test critic2-1.2.2@localhost
verdi code test wannier90-4.0.1@localhost
verdi code test skeaf_v1p3p0_r149@localhost
verdi code test wan2skeaf@localhost
verdi code test phonopy-3.5.1@localhost
verdi code test python-3.12@localhost
```

A manual QE-app Wannier run also completed the QE bands, NSCF,
`pw2wannier90`, Wannier optimization, and Wannier plotting stages with the
environment-activated Wannier90 code. These checks validate executable
availability and the matching local MPI runtime. They do not replace separate
scientific validation of every optional post-processing path.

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
