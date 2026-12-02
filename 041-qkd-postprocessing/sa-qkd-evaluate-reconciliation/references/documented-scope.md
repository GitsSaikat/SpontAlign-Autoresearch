# Documented scope

compare Cascade, Winnow, or suitable LDPC reconciliation with leakage and failure accounting.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tno_qkd_key_rate-0128` — WinnowCorrector.summary(self) -> WinnowCorrectorOutput; retained lines 1582–1595.
- `tno_qkd_key_rate-0100` — CascadeCorrector.summary(self) -> CascadeCorrectorOutput; retained lines 1265–1279.
- `tno_qkd_key_rate-0107` — src/tno/quantum/communication/qkd_key_rate/classical/winnow.py; retained lines 1359–1416.
- `qosst-1302` — Link between parameters estimation and secret key rate calculations; retained lines 22886–22889.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `sequence-0695` — Cascade.performance_measure(self) -> None.
- `sequence-0686` — Cascade.push(self, keylen: int, frame_num=math.inf, run_time=math.inf) -> None.
- `sequence-0682` — pair_cascade_protocols(sender: 'Cascade', receiver: 'Cascade') -> None.
