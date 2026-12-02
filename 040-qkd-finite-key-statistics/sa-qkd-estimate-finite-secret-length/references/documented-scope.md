# Documented scope

derive an accepted finite-block key length from an applicable entropy bound and public leakage.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tno_qkd_key_rate-0106` — PrivacyAmplification.do_hash(self, message: Message, entropy: float) -> str; retained lines 1340–1354.
- `tno_qkd_key_rate-0168` — class BB84FiniteKeyRateEstimate; retained lines 2226–2233.
- `qosst-0288` — Privacy amplification; retained lines 6178–6192.
- `openqkdsecurity-0023` — 3.2.7 Key Rate Modules; retained lines 1206–1418.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `tno_qkd_key_rate-0171` — BB84FiniteKeyRateEstimate._extract_parameters(self, x: NDArray[np.float64]) -> dict[str, NDArray[np.float64]].
- `qosst-1050` — Error correction and privacy amplification.
- `qosst-1411` — FiniteSizeSimulator.snr(self) -> float.
