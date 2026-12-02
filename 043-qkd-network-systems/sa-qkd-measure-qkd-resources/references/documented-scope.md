# Documented scope

compare end-to-end QKD yield, latency, computation, and reliability at matched security.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tno_qkd_key_rate-0030` — Corrector.calculate_key_reconciliation_rate(self, *, exposed_bits: bool=False) -> float; retained lines 580–592.
- `sequence-0873` — ThroughputMetric.collect(self, owner_name: str, storage: InMemoryStorage) -> dict[str, Any]; retained lines 14556–14567.
- `qosst-1302` — Link between parameters estimation and secret key rate calculations; retained lines 22886–22889.
- `tno_qkd_key_rate-0107` — src/tno/quantum/communication/qkd_key_rate/classical/winnow.py; retained lines 1359–1416.
- `tno_qkd_key_rate-0084` — src/tno/quantum/communication/qkd_key_rate/classical/cascade.py; retained lines 1026–1099.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `sequence-0695` — Cascade.performance_measure(self) -> None.
- `qosst-1301` — Secret key rate in CV-QKD.
