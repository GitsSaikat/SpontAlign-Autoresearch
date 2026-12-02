# Documented scope

turn QKD results into explanatory understanding and the next informative research question.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `openqkdsecurity-0030` — OpenQKDSecurity Version 2.2; retained lines 3252–3284.
- `qosst-1302` — Link between parameters estimation and secret key rate calculations; retained lines 22886–22889.
- `openqkdsecurity-0023` — 3.2.7 Key Rate Modules; retained lines 1206–1418.
- `tno_qkd_key_rate-0020` — src/tno/quantum/communication/qkd_key_rate/classical/__init__.py; retained lines 462–480.
- `tno_qkd_key_rate-0179` — src/tno/quantum/communication/qkd_key_rate/quantum/bbm92.py; retained lines 2408–2480.
- `tno_qkd_key_rate-0151` — src/tno/quantum/communication/qkd_key_rate/quantum/bb84.py; retained lines 1899–2001.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qosst-1301` — Secret key rate in CV-QKD.
