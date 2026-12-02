# Documented scope

identify informative QKD research gaps without conflating incompatible security results.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `openqkdsecurity-0030` — OpenQKDSecurity Version 2.2; retained lines 3252–3284.
- `tno_qkd_key_rate-0179` — src/tno/quantum/communication/qkd_key_rate/quantum/bbm92.py; retained lines 2408–2480.
- `openqkdsecurity-0028` — 4.2 Diagnosing Common Problems; retained lines 1794–3244.
- `tno_qkd_key_rate-0185` — BBM92AsymptoticKeyRateEstimate.__init__(self, detector: Detector, detector_alice: Detector | None=None, **kwargs: Any) -> None; retained lines 2619–2629.
- `qosst-1420` — Simulator.covariance(self) -> Tuple[float, float, float]; retained lines 25659–25691.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `tno_qkd_key_rate-0191` — BBM92FiniteKeyRateEstimate._extract_parameters(self, x: NDArray[np.float64]) -> dict[str, NDArray[np.float64]].
- `openqkdsecurity-0002` — OpenQKDSecurity_Version_2_User_Guide.pdf.
