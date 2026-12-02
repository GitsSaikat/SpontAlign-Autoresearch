# Documented scope

choose sampling and confidence methods that support the intended QKD proof.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tno_qkd_key_rate-0155` — bound_f(number_of_pulses: int, probability: float, epsilon: NDArray[np.float64]) -> NDArray[np.float64]; retained lines 2038–2050.
- `qosst-1410` — class FiniteSizeSimulator; retained lines 25514–25538.
- `openqkdsecurity-0028` — 4.2 Diagnosing Common Problems; retained lines 1794–3244.
- `qosst-1302` — Link between parameters estimation and secret key rate calculations; retained lines 22886–22889.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `tno_qkd_key_rate-0104` — PrivacyAmplification.__init__(self, observed_pulses_basis_x: int, error_rate_basis_x: float) -> None.
- `tno_qkd_key_rate-0171` — BB84FiniteKeyRateEstimate._extract_parameters(self, x: NDArray[np.float64]) -> dict[str, NDArray[np.float64]].
- `qosst-1411` — FiniteSizeSimulator.snr(self) -> float.
