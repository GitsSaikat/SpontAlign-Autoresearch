# Documented scope

compare prepare-and-measure, entanglement-based, MDI, and DI proposals under aligned assumptions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tno_qkd_key_rate-0179` — src/tno/quantum/communication/qkd_key_rate/quantum/bbm92.py; retained lines 2408–2480.
- `tno_qkd_key_rate-0173` — src/tno/quantum/communication/qkd_key_rate/quantum/bb84_single_photon.py; retained lines 2300–2340.
- `tno_qkd_key_rate-0151` — src/tno/quantum/communication/qkd_key_rate/quantum/bb84.py; retained lines 1899–2001.
- `openqkdsecurity-0023` — 3.2.7 Key Rate Modules; retained lines 1206–1418.
- `qosst-1302` — Link between parameters estimation and secret key rate calculations; retained lines 22886–22889.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `sequence-0460` — EntanglementSwappingB.create(cls, owner: Node, name: str, hold_memo: Memory, **kwargs) -> 'EntanglementSwappingB'.
- `sequence-0224` — Two Node Entanglement Distribution.
