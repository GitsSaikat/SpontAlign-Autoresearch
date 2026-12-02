# Documented scope

carry a broad QKD question through a bounded scientific investigation.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tno_qkd_key_rate-0173` — src/tno/quantum/communication/qkd_key_rate/quantum/bb84_single_photon.py; retained lines 2300–2340.
- `tno_qkd_key_rate-0151` — src/tno/quantum/communication/qkd_key_rate/quantum/bb84.py; retained lines 1899–2001.
- `qosst-1302` — Link between parameters estimation and secret key rate calculations; retained lines 22886–22889.
- `sequence-0237` — Running the Simulation; retained lines 4913–4929.
- `sequence-0671` — class BB84Message; retained lines 11943–11960.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `sequence-0674` — BB84.push(self, length: int, key_num: int, run_time=math.inf) -> None.
- `tno_qkd_key_rate-0171` — BB84FiniteKeyRateEstimate._extract_parameters(self, x: NDArray[np.float64]) -> dict[str, NDArray[np.float64]].
