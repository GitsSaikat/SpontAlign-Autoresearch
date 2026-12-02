# Documented scope

cross-check QKD conventions and calculations using exact tiny references.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tno_qkd_key_rate-0153` — compute_gain_and_error_rate(detector: Detector, mu: ArrayLike, attenuation: float) -> tuple[NDArray[np.float64], NDArray[np.float64]]; retained lines 2015–2028.
- `tno_qkd_key_rate-0174` — compute_gain_and_error_rate(detector: Detector, attenuation: float) -> tuple[float, float]; retained lines 2341–2356.
- `sequence-0237` — Running the Simulation; retained lines 4913–4929.
- `sequence-0671` — class BB84Message; retained lines 11943–11960.
- `qkdnetsim-0013` — Quantum Key Distribution Network Simulation Module for NS-3; retained lines 476–483.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `sequence-0674` — BB84.push(self, length: int, key_num: int, run_time=math.inf) -> None.
- `tno_qkd_key_rate-0017` — src/tno/quantum/communication/qkd_key_rate/_utils/entropy.py.
