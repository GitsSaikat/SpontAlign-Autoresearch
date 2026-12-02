# Documented scope

design and test key verification with a quantified failure budget.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tno_qkd_key_rate-0106` — PrivacyAmplification.do_hash(self, message: Message, entropy: float) -> str; retained lines 1340–1354.
- `tno_qkd_key_rate-0105` — PrivacyAmplification.get_entropy_estimate(self, error_correction_loss: int=0) -> float; retained lines 1324–1339.
- `tno_qkd_key_rate-0102` — class can be used to compute the hash of an error corrected string. The length of the; retained lines 1290–1306.
- `qosst-0263` — Error correction; retained lines 5917–5940.
- `qosst-0895` — Reception of a message; retained lines 15305–15333.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qosst-1050` — Error correction and privacy amplification.
- `sequence-0790` — QuantumRouter.receive_message(self, src: str, msg: 'Message') -> None.
