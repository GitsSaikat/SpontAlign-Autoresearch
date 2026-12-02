# Documented scope

prespecify a fair QKD comparison with explicit security and resource definitions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `openqkdsecurity-0030` — OpenQKDSecurity Version 2.2; retained lines 3252–3284.
- `qosst-0421` — class AliceSignalGenerationConfiguration; retained lines 7661–7666.
- `qosst-0454` — class BobDSPEqualizerConfiguration; retained lines 7993–7998.
- `tno_qkd_key_rate-0168` — class BB84FiniteKeyRateEstimate; retained lines 2226–2233.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `tno_qkd_key_rate-0171` — BB84FiniteKeyRateEstimate._extract_parameters(self, x: NDArray[np.float64]) -> dict[str, NDArray[np.float64]].
- `qosst-0174` — Configuration.
- `tno_qkd_key_rate-0191` — BBM92FiniteKeyRateEstimate._extract_parameters(self, x: NDArray[np.float64]) -> dict[str, NDArray[np.float64]].
