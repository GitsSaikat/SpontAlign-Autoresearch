# Documented scope

Select and validate analytic, adjoint, backpropagation, parameter-shift, or stochastic gradients.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pennylane-0056` — CODE EXAMPLE: Adjoint with device_vjp for probs measurement; retained lines 1402–1426.
- `pennylane-0054` — DOCUMENTATION: Interfaces > Differentiability and training > Simulator-only differentiation; retained lines 1359–1374.
- `pennylane-0055` — CODE EXAMPLE: Adjoint with finite shots raises DeviceError; retained lines 1375–1401.
- `pennylane-0057` — CODE EXAMPLE: Adjoint differentiation with expectation value; retained lines 1427–1453.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
