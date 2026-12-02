# Documented scope

test a selected QKD result using fresh data and frozen scientific assumptions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `openqkdsecurity-0030` — OpenQKDSecurity Version 2.2; retained lines 3252–3284.
- `openqkdsecurity-0017` — 3.2.1 Adding New Parameters; retained lines 818–845.
- `openqkdsecurity-0013` — 3.1.1 Adding Parameters to Presets; retained lines 494–571.
- `tno_qkd_key_rate-0169` — BB84FiniteKeyRateEstimate.__init__(self, detector: Detector, number_of_pulses: int=int(1000000000000.0), number_of_decoy: int=2, **kwargs: Any) -> None; retained lines 2234–2244.
- `sequence-0208` — Running the Simulation; retained lines 4064–4079.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `tno_qkd_key_rate-0171` — BB84FiniteKeyRateEstimate._extract_parameters(self, x: NDArray[np.float64]) -> dict[str, NDArray[np.float64]].
- `tno_qkd_key_rate-0191` — BBM92FiniteKeyRateEstimate._extract_parameters(self, x: NDArray[np.float64]) -> dict[str, NDArray[np.float64]].
