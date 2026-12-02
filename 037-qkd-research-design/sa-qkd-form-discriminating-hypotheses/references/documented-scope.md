# Documented scope

turn a QKD observation into falsifiable explanations and informative comparisons.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qosst-1116` — OptimizationResults.__init__(self, configuration: Configuration, num_rep: int, excess_noise_bob: np.ndarray, transmittance: np.ndarray, photon_number: np.ndarray, datetimes: np.ndarray, electronic_noise: np.ndarray, shot_noise: np.ndarray, source_script: str, command_line: str, parameters: Dict) -> None; retained lines 19320–19337.
- `tno_qkd_key_rate-0131` — class OptimizationError; retained lines 1686–1693.
- `qosst-1302` — Link between parameters estimation and secret key rate calculations; retained lines 22886–22889.
- `tno_qkd_key_rate-0140` — _fallback_key_rate_estimate(x: NDArray[np.float64], last_x: NDArray[np.float64], last_positive_key_rate: float) -> float; retained lines 1778–1796.
- `tno_qkd_key_rate-0151` — src/tno/quantum/communication/qkd_key_rate/quantum/bb84.py; retained lines 1899–2001.
- `openqkdsecurity-0023` — 3.2.7 Key Rate Modules; retained lines 1206–1418.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qosst-1301` — Secret key rate in CV-QKD.
