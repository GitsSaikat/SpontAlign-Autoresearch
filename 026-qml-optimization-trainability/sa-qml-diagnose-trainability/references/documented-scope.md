# Documented scope

Investigate vanishing gradients, barren-plateau hypotheses, and optimization failure.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pennylane-0066` — CODE EXAMPLE: JAXopt GradientDescent optimization of a jitted QNode; retained lines 1701–1730.
- `pennylane-0036` — CODE EXAMPLE: Parameter initialization with BasicEntanglerLayers.shape; retained lines 884–914.
- `pennylane-0108` — CODE EXAMPLE: QNode with AmplitudeDamping channel on default.mixed; retained lines 2730–2750.
- `pennylane-0069` — DOCUMENTATION: NumPy interface > Quantum gradients > Differentiable and non-differentiable arguments; retained lines 1801–1824.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
