# Documented scope

Implement and evaluate a quantum Born machine or related generative model.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pennylane-0056` — CODE EXAMPLE: Adjoint with device_vjp for probs measurement; retained lines 1402–1426.
- `qiskit_aer-0022` — Simulate a GHZ state circuit with SamplerV2; retained lines 627–655.
- `pennylane-0055` — CODE EXAMPLE: Adjoint with finite shots raises DeviceError; retained lines 1375–1401.
- `pennylane-0053` — DOCUMENTATION: Unsupported gradient configurations > Adjoint differentiation; retained lines 1288–1358.
- `pennylane-0069` — DOCUMENTATION: NumPy interface > Quantum gradients > Differentiable and non-differentiable arguments; retained lines 1801–1824.
- `mitiq-0096` — Error mitigation with Pennylane on IBMQ backends — Mitiq 1.1.0 documentation; retained lines 20923–21094.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
