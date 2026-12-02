# Documented scope

fit device parameters while accounting for uncertainty and model discrepancy.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qutip-0418` — [`"aaa"` Fit Power Spectrum using AAA Algorithm](#id7); retained lines 26337–26402.
- `qutip-0416` — [`"ps"` Fit Power Spectrum with Lorentzians](#id5); retained lines 26151–26236.
- `qtcad-1307` — 4.3.3. Simulation parameters; retained lines 73103–73148.
- `meep-0549` — Transmission Spectrum; retained lines 26010–26151.
- `meep-0364` — Transmission Spectrum; retained lines 14636–14805.
- `scqubits-0720` — scqubits.utils.spectrum\_utils.has\_degeneracy; retained lines 44805–44814.
- `scqubits-0713` — scqubits.utils.spectrum\_utils.convert\_opstring\_to\_qobj; retained lines 44650–44661.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
