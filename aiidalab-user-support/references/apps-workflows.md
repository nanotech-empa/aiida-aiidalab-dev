# Applications, compatibility, and workflow guidance

## Upgrades and old results

- Record exact versions before and after an upgrade.
- App plugins may not update with the app. Use supported app management, not arbitrary `pip install --upgrade`.
- “App incompatible” is a signal, not a diagnosis; capture dependency evidence.
- Do not equate a broken result panel with data loss.
- Refresh resources or select codes manually only when supported by the current app.
- A temporary downgrade requires an exact known-working version and preservation of the current error report; avoid hybrid environments.

## Native runtime installation versus workflow execution

Locate the maintained app/setup recipe before recommending another bootstrap.
Capture the actual executable, architecture, library-loader error and selected
runtime version. A resolver or `pip check` can succeed while a native library
requires a newer glibc than the host; this is not proof that system glibc must
be upgraded. Check for a compatible build or the release's official build route
while preserving the user's selected scientific version and existing system.

Keep four observations separate: executable acquisition/install, imports or
module/MPI checks, AiiDA Computer/Code registration, and actual workflow
execution with parsed results/reopening. Reusing a preinstalled module is not
fresh-install evidence. Match the executable variant and MPI to the Code; a
serial binary does not become MPI-capable by launching several copies.

## Shared assistant connection and simulation import

ChatGPT/Codex needs the complete official CLI package for the Linux
architecture and the user's own **Sign in with ChatGPT** session. A CLI with
missing `codex-code-mode-host` can appear installed while app tools fail.
For the EMPA distribution use the shared installer option `--with-codex`.
OpenAI API, Anthropic and CSCS use their own keys in **Connection**.

For a saved STM simulation, open the assistant's **Import simulations** link,
confirm the selected record and click **Import into AiiDA**. Open the STM
viewer from the link produced by that form. AiiDA uses the receiving profile's
local PK while preserving the imported workflow UUID.

## Workflow triage

For CP2K WFN reuse, distinguish an optional automatically discovered candidate
from a required user-supplied restart path. An old imported candidate may be
unreadable while the selected destination works. Report/skip an unusable
optional candidate and retain the normal fresh-SCF route; a real destination
connection error or invalid explicit restart still requires diagnosis. Inspect
the parent's actual walltime/restart handling before assuming a native timeout
should stop all automatic continuation.

- Ask for the scientific objective before choosing an app.
- Periodic nanoribbon energy/spin comparisons may require the Nanoribbons/QE path with k-point sampling; a CP2K surface workflow without required k points is not equivalent.
- Verify current prerequisites for Raman, STM/STS, AFM, PDOS, Bader, orbital, unfolding, and adsorption workflows.
- “Structure as is” must be scientifically justified, not used merely to bypass relaxation.
- Do not decode an exit integer without process class and report.
- Do not copy nodes, tasks, walltime, or k-pool settings from unrelated systems.

## ORCA app: geometry, orbitals, CASCI, Dyson, Kondo, IR and Raman

Use the application-owned guides in
[nanotech-empa/aiidalab-orca](https://github.com/nanotech-empa/aiidalab-orca)
for actual GUI steps. The GitHub entry point is `docs/agents/README.md`; its
Markdown sources are shipped under `src/aiidalab_orca/knowledge/`. Inspect the
installed/release or preview revision if the default branch has older content.
The [GitHub agent guide](https://github.com/nanotech-empa/aiidalab-orca/blob/main/docs/agents/README.md)
is the public entry point; prefer the installed guide for current capabilities.

In the AiiDAlab chat, the guides are delivered before the model is called,
independently of whether the provider is OpenAI, Claude or Gemini. Consult
`read_workflow_guide` with `orca.app` first, then `orca.casci-kondo` for common
orbitals/CASCI/Dyson/Kondo or `orca.vibrations` for harmonic IR/Raman. Content
hashes identify the instructions actually consulted. The Git checkout and an
old memory excerpt do not override the installed app's current tools or guide.

The general guide covers molecule import, geometry/SCF settings and resources,
goal-first navigation, QRO/UNO inspection, reviewed active spaces and charge/spin
batches, complete Dyson peak maps, Kondo channel maps and the separate image
rendering step. It links to official ORCA documentation for native methods.
Use the manual version matching the real executable; native ORCA capabilities
do not prove that the GUI exposes them. The embedded chat currently has no web
search/browser tool and must not claim it fetched those links or searched literature.

For IR/Raman, prefer a matching stored optimization. Opening a stored converged
SCF result submits nothing and does not establish geometry convergence. The
advanced fixed-geometry route requires explicit acknowledgement and records
unverified stationarity; there is no gradient-check option. Changing functional
or basis excludes an incompatible optimization match. New-draft settings never
modify the displayed stored reference. XPS is a work-in-progress placeholder;
Separate QPU/DMRG research and recovery jobs are outside this standard app-help route.

For the quantum-assisted energy preview, read `orca.quantum-energy` when the
installed catalog offers it; its canonical source is ORCA PR #36. Starting from
confirmed fixed orbitals/active space, distinguish ORCA CASCI (no export), PySCF
diagonalization of the full exported Hamiltonian (optional reference), and PySCF
diagonalization in the QPU/simulator-selected subspace. Export does not first
solve the full CASCI. Each export/circuit/sample/solve stage has separate
review, submit and refresh actions; opening a workspace or saved ORCA comparison
submits nothing. Requesting more energy levels alone can reuse the Hamiltonian
and samples with a capable worker. Four is a default on current workers, while
legacy Codes may retain the former limit. Inspect available-space/memory limits,
coverage and S²; fixed M_S is not a pure-spin selection. Do not equate ideal
simulator validation with hardware validation, tigu deployment or quantum advantage.

## Scientific guardrail

Explain options and prepare inputs, but require expert confirmation before changing spin, charge, periodicity, k points, smearing, convergence, gas/substrate models, energy-comparison methodology, reuse of partial workflows, or expensive submission.

## Bug reports

Prefer the app's bug-report facility when it captures traceback and environment. Remove identifiers and secrets. Include reproduction, versions, process UUID when shareable, and whether a prior version works.


## Shared chat and atomistic structure editing

For structure-editor help, read the active app guide and the shared chat's
`structure_editor_guide`. ORCA, PythTB and the Surfaces/Nanoribbons structure
managers can expose the same inspect/preview/apply/undo contract. Current tool
schemas establish access; abstract spin-model and postprocessing pages do not
necessarily own an atomistic editor. Instructions alone do not change a structure.

Read one-based atom indices, Cartesian coordinates, selection and distance-based
neighbors before editing. Clarify an ambiguous attachment site and the chemical
meaning of CH2. Making an existing CH into CH2 normally adds one H to that carbon;
adding the native Methylene =CH2 template adds a carbon and two H. A periodic
image neighbor is not a dangling termination. Distance-based neighbors do not
establish bond order, hybridization, charge or spin. Hydrogenation of an aromatic
edge may change the pi model and planarity and needs that physical choice.

The native editor uses an action vector, a separate pivot and an angle in degrees
for rotations. Select the complete moving fragment including hydrogens. Defining
points “From selection” may clear the selection; reselect the moving atoms before
Rotate. To change elements leave the group selector empty, choose the element and
use Modify selected. Add to selected uses native covalent radii unless an explicit
length override was chosen. Never use the functional-group Modify operation as a
general hydrogen-count setter; it can append H while retaining existing H.

Preserve native group distances and angles. An attachment vector alone leaves the
group's azimuth arbitrary. For a CH2 group on a GNR in XY, the H-H direction can
follow Z, with H on opposite sides of the sheet. The shared preview orients a
rigid two-H template using the actual local heavy-atom plane normal when defined;
an explicit pair direction and additional torsion are available. A tilted sheet
uses its own normal. Inspect the reported reference and geometry; an undefined
plane needs an explicit choice, not a global-Z assumption. The native template
catalog and manual editor controls remain unchanged by this chat integration.

Preview first, inspect actual formula, indices, distances/orientation and contact
warnings, apply to the unchanged revision and read back the modified atoms. Undo
is limited to the last unchanged draft. Chemical edits require a fresh scientific
review, including charge/spin. These tools run no optimization/calculation,
store no nodes and publish nothing. Never alter an immutable source structure.
