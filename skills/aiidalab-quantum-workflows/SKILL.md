---
name: aiidalab-quantum-workflows
description: Connect an installed AiiDAlab quantum-energy workflow and its AiiDA provenance to Qiskit guidance for fermionic models, SQD, Runtime or mitigation. Use for ORCA active-space export and simulator or hardware energy comparisons.
---

# Connect an app workflow to Qiskit guidance

Inspect the active app's installed guide and tools first. For ORCA use `orca.quantum-energy` if present. Identify the originating process UUID, selected orbitals **in order**, electron/spin sector, charge and the Hamiltonian/export identity. A changed active space or orbital ordering can invalidate a previous circuit or set of samples. Use the app's stored scientific inputs and conventions.

Keep three calculations distinct: direct ORCA CASCI, a classical reference that diagonalizes the full exported active-space Hamiltonian, and a solve restricted to configurations selected by measurement or simulation. Match Hamiltonian, sector, state/root and energy convention (including offsets and units) before reporting a difference. If assignments are unresolved, give the labeled energies separately. Fixed spin projection alone does not prove a spin-pure state.

Consult only the upstream skills relevant to the question:

| Decision | Qiskit skill |
| --- | --- |
| Fermion encoding, ansatz, circuit or small classical validation | `simulate-fermionic-systems` |
| Classical diagonalization of the sampled subspace, solver or multiple roots | `select-sqd-eigensolver` |
| Error mitigation for a specified circuit, observable and backend | `select-error-mitigation` |
| Porting user code between Qiskit Runtime interfaces | `migrate-qiskit-ibm-runtime` |
| Moving a user's local workflow to IBM Managed Workflows | `managed-workflows-quickstart` |

Distinguish advice from operations exposed by the current app, backend and credentials. Label simulator results and hardware measurements separately. Preparing an export, constructing a circuit, submitting a workload and reading its result are distinct stages. Report the highest completed stage and relevant process or job identifiers. A missing upstream skill can be offered for installation through the host; use its original Qiskit package.
