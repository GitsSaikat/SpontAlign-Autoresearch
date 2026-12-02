# Documented scope

verify raw-key selection and public information flow through QKD postprocessing.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tno_qkd_key_rate-0172` — BB84FiniteKeyRateEstimate.optimize_rate(self, *, attenuation: float, x0: ArrayLike | None=None, bounds: list[tuple[float, float]] | None=None) -> tuple[dict[str, NDArray[np.float64]], float]; retained lines 2264–2295.
- `tno_qkd_key_rate-0151` — src/tno/quantum/communication/qkd_key_rate/quantum/bb84.py; retained lines 1899–2001.
- `sequence-0671` — class BB84Message; retained lines 11943–11960.
- `qosst-0895` — Reception of a message; retained lines 15305–15333.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `sequence-0679` — BB84.received_message(self, src: str, msg: 'Message') -> None.
- `tno_qkd_key_rate-0171` — BB84FiniteKeyRateEstimate._extract_parameters(self, x: NDArray[np.float64]) -> dict[str, NDArray[np.float64]].
- `sequence-0674` — BB84.push(self, length: int, key_num: int, run_time=math.inf) -> None.
