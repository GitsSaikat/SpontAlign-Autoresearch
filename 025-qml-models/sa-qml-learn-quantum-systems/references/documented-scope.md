# Documented scope

Design learning tasks involving quantum-state properties, phases, dynamics, or processes.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `mitiq-0108` — Defining Hamiltonians as Linear Combinations of Pauli Strings — Mitiq 1.1.0 documentation; retained lines 25296–25502.
- `pennylane-0143` — CODE EXAMPLE: Compute von Neumann entropy with qml.math.vn_entropy; retained lines 3720–3737.
- `pennylane-0142` — DOCUMENTATION: Release 0.25.0 > Relative entropy is now available in qml.qinfo 💥; retained lines 3681–3719.
- `pennylane-0099` — CODE EXAMPLE: Build molecular Hamiltonian with qp.qchem.molecular_hamiltonian; retained lines 2481–2498.
- `qiskit_aer-0009` — Density Matrix and Matrix Product State Simulation; retained lines 172–190.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pennylane-0097` — DOCUMENTATION: Quantum Chemistry > Building the electronic Hamiltonian.
