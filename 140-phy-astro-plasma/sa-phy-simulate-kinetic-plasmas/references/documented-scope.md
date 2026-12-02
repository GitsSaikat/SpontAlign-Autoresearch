# Documented scope

study particle-in-cell dynamics with controlled numerical artifacts.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `warpx:73` — Source/Particles/Deposition/VarianceAccumulationBuffer.H; retained lines 5637–5687.
- `plasmapy:5` — docs/particles/nuclear.rst; retained lines 1577–1628.
- `plasmapy:6` — docs/notebooks/particles/ace.ipynb; retained lines 1901–2145.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `warpx:72` — Source/Particles/Deposition/TemperatureDepositionTypes.H.
