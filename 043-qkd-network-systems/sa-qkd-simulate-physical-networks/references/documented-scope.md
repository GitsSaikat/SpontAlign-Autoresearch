# Documented scope

study QKD physical/protocol timing with SeQUeNCe under explicit abstractions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sequence-0796` — class QKDNode; retained lines 13577–13615.
- `sequence-0246` — class FockQuantumChannel; retained lines 5020–5033.
- `tno_qkd_key_rate-0160` — class BB84FullyAsymptoticKeyRateEstimate; retained lines 2124–2130.
- `tno_qkd_key_rate-0164` — class BB84AsymptoticKeyRateEstimate; retained lines 2173–2179.
- `openqkdsecurity-0033` — Current Status; retained lines 3321–3334.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `sequence-0668` — sequence/qkd/BB84.py.
- `tno_qkd_key_rate-0171` — BB84FiniteKeyRateEstimate._extract_parameters(self, x: NDArray[np.float64]) -> dict[str, NDArray[np.float64]].
