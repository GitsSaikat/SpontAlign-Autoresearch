# Documented scope

cross-check QOSST or independent CV key-rate calculations against applicable theory.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qosst-1420` — Simulator.covariance(self) -> Tuple[float, float, float]; retained lines 25659–25691.
- `qosst-1327` — GaussianUntrustedHomodyneAsymptotic._holevo_bound(Va: float, T: float, xi: float) -> float; retained lines 23362–23377.
- `qosst-1315` — GaussianTrustedHeterodyneAsymptotic._holevo_bound(Va: float, T: float, xi: float, eta: float, Vel: float) -> float; retained lines 23166–23183.
- `openqkdsecurity-0028` — 4.2 Diagnosing Common Problems; retained lines 1794–3244.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
