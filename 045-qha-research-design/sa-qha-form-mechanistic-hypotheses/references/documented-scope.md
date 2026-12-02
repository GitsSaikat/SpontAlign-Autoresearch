# Documented scope

turn a device observation into testable physical and numerical explanations.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qtcad-0810` — 10.6.2. Effect of spin–orbit coupling on the spectrum; retained lines 45045–45109.
- `scqubits-0206` — Charge-coupled impedance noise; retained lines 19336–19380.
- `meep-0341` — Diffraction Spectrum of a Binary Grating; retained lines 11232–11235.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qtcad-0923` — 17.7. Mesh asymmetry and convergence.
- `meep-0108` — Why are there strange peaks in my reflectance/transmittance spectrum when modeling planar or periodic structures?.
- `scqubits-0068` — Spectrum lookup: converting between bare and dressed indices.
- `qutip-0444` — Emission spectrum.
