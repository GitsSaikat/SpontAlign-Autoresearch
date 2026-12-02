# Documented scope

Build and audit noise models relevant to a quantum-learning question.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pennylane-0108` — CODE EXAMPLE: QNode with AmplitudeDamping channel on default.mixed; retained lines 2730–2750.
- `qiskit_aer-0030` — Define Thermal Relaxation Noise Model; retained lines 802–847.
- `pennylane-0109` — CODE EXAMPLE: Create NoiseModel with meas_map for readout noise; retained lines 2751–2778.
- `pennylane-0112` — CODE EXAMPLE: Convert Qiskit noise model to PennyLane NoiseModel; retained lines 2848–2878.
- `qiskit_aer-0027` — Add All-Qubit Quantum Error to Noise Model; retained lines 766–785.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qiskit_aer-0028` — Noise Model Examples > Example 2: T1/T2 thermal relaxation.
