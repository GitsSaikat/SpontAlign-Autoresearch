# Documented scope

fit superconducting circuit parameters while testing identifiability and model adequacy.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scqubits-0392` — scqubits.FluxQubit.get\_spectrum\_vs\_paramvals; retained lines 33333–33356.
- `qutip-0418` — [`"aaa"` Fit Power Spectrum using AAA Algorithm](#id7); retained lines 26337–26402.
- `scqubits-0418` — scqubits.Fluxonium.get\_spectrum\_vs\_paramvals; retained lines 34142–34165.
- `qutip-0416` — [`"ps"` Fit Power Spectrum with Lorentzians](#id5); retained lines 26151–26236.
- `meep-0549` — Transmission Spectrum; retained lines 26010–26151.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `sqcircuit-0020` — Circuit Spectrum.
- `sqcircuit-0017` — Circuit Spectrum.
