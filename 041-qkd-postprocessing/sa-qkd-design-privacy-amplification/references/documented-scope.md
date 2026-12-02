# Documented scope

apply proof-compatible seeded privacy amplification to an established entropy bound.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tno_qkd_key_rate-0106` — PrivacyAmplification.do_hash(self, message: Message, entropy: float) -> str; retained lines 1340–1354.
- `tno_qkd_key_rate-0105` — PrivacyAmplification.get_entropy_estimate(self, error_correction_loss: int=0) -> float; retained lines 1324–1339.
- `tno_qkd_key_rate-0103` — class PrivacyAmplification; retained lines 1307–1314.
- `qosst-0288` — Privacy amplification; retained lines 6178–6192.
- `qosst-1099` — Bob.privacy_amplification(self) -> bool; retained lines 19119–19170.
- `openqkdsecurity-0028` — 4.2 Diagnosing Common Problems; retained lines 1794–3244.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qosst-1050` — Error correction and privacy amplification.
