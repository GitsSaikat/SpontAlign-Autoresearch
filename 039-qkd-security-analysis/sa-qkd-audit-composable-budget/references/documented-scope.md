# Documented scope

verify correctness, secrecy, abort, and authentication accounting across QKD blocks.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tno_qkd_key_rate-0106` — PrivacyAmplification.do_hash(self, message: Message, entropy: float) -> str; retained lines 1340–1354.
- `tno_qkd_key_rate-0105` — PrivacyAmplification.get_entropy_estimate(self, error_correction_loss: int=0) -> float; retained lines 1324–1339.
- `openqkdsecurity-0023` — 3.2.7 Key Rate Modules; retained lines 1206–1418.
- `tno_qkd_key_rate-0103` — class PrivacyAmplification; retained lines 1307–1314.
- `openqkdsecurity-0030` — OpenQKDSecurity Version 2.2; retained lines 3252–3284.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qosst-1050` — Error correction and privacy amplification.
- `qosst-1411` — FiniteSizeSimulator.snr(self) -> float.
