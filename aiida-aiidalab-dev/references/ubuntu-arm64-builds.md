# Ubuntu Docker on Apple Silicon/ARM64

Use this procedure when an AiiDA/AiiDAlab dependency with a native extension must be installed in the user's Ubuntu container running on an Apple Silicon Mac.

## Diagnose before building

- Confirm that the container and compiler are native ARM64 with `uname -m`, `/usr/bin/gcc -dumpmachine`, and `python --version`. Expect `aarch64`/`aarch64-linux-gnu` unless the container was intentionally started as `linux/amd64`.
- Prefer a compatible `manylinux ... aarch64` wheel. Do not compile an obsolete release merely to preserve an old pin when the supported newer backend line provides Python 3.12 ARM wheels.
- Inspect only build-related environment state before a source build:

```bash
env | sort | rg '^(CC|CXX|CFLAGS|CPPFLAGS|LDFLAGS|AR|AS|LD|HOST|BUILD|CONDA_BUILD|CMAKE|MESON|_PYTHON_SYSCONFIGDATA_NAME)='
```

Conda may leak an x86 cross-toolchain into the ARM container, for example `CC=x86_64-conda-linux-gnu-cc`, `HOST=x86_64-conda-linux-gnu`, or `CFLAGS=-march=nocona`. Such values can make a valid ARM source package fail. Treat them as environment state; do not encode a machine-specific workaround in project metadata.

## Build with the native Ubuntu toolchain

When no ARM wheel exists, remove inherited cross-build variables for that command and use the native Ubuntu compiler:

```bash
env -u AR -u AS -u BUILD -u CFLAGS -u CPPFLAGS -u HOST -u LD -u LDFLAGS \
  -u CC -u CXX CC=/usr/bin/gcc CXX=/usr/bin/g++ \
  python -m pip install --no-cache-dir PACKAGE
```

Tested example for the Vibroscopy environment:

```bash
env -u AR -u AS -u BUILD -u CFLAGS -u CPPFLAGS -u HOST -u LD -u LDFLAGS \
  -u CC -u CXX CC=/usr/bin/gcc CXX=/usr/bin/g++ \
  python -m pip install --no-deps --no-cache-dir 'euphonic==1.4.5'
```

Use `--no-build-isolation` only when the source package omits a known build dependency and that dependency is already verified in the active environment. Do not use it as a general fix.

## Verify

- Run `python -m pip check`.
- Record Python, AiiDA, application, backend, and native-package versions.
- Import the native package and load the affected AiiDA/AiiDAlab entry points.
- If the package supplies a scientific executable or AiiDA code, verify its architecture and run a focused smoke calculation before calling the environment reusable.
- For ORCA, source-built Open MPI must include Fortran support and pass numeric-type lookup probes. Validate serial and multi-process PBE0/RIJCOSX through AiiDA; a successful small HF run is insufficient. Follow the [ORCA installation gate](local-development-codes.md#orca-and-open-mpi-numeric-type-support).
