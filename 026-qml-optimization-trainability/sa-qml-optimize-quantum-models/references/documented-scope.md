# Documented scope

Select and diagnose optimization of a quantum or hybrid objective.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pennylane-0075` — CODE EXAMPLE: AdamOptimizer with step_and_cost and PauliZ expval; retained lines 1960–1984.
- `pennylane-0076` — CODE EXAMPLE: Using SPSA gradient as a differentiation method; retained lines 1985–2002.
- `pennylane-0072` — CODE EXAMPLE: Optax Adam optimization of a QNode; retained lines 1866–1901.
- `pennylane-0077` — DOCUMENTATION: Release 0.20.0 > New features since last release > New and improved quantum-aware optimizers; retained lines 2003–2042.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
