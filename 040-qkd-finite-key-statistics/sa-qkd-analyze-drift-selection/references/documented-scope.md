# Documented scope

detect calibration drift, nonstationarity, and biased acceptance that alter QKD inference.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sequence-0332` — class AbsorptiveMemory; retained lines 6783–6889.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qosst-1295` — Homodyne detection.
- `qosst-1040` — One time calibration.
- `qosst-1296` — Heterodyne detection.
- `tno_qkd_key_rate-0171` — BB84FiniteKeyRateEstimate._extract_parameters(self, x: NDArray[np.float64]) -> dict[str, NDArray[np.float64]].
- `tno_qkd_key_rate-0191` — BBM92FiniteKeyRateEstimate._extract_parameters(self, x: NDArray[np.float64]) -> dict[str, NDArray[np.float64]].
- `tno_qkd_key_rate-0136` — Detector.customise(self, name: str | None=None, jitter_source: float | None=None, jitter_detector: float | None=None, dead_time: float | None=None, detection_window: float | None=None, efficiency_system: float | None=None, polarization_drift: float | None=None, error_detector: float | None=None, dark_count_frequency: float | None=None, dark_count_rate: float | None=None, detection_frequency: float | None=None, interval: float | None=None, efficiency_detector: float | None=None, efficiency_party: float | None=None) -> Detector.
