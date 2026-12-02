# Documented scope

build discount, forward and credit curves with verified conventions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `quantlib:27` — Examples/MulticurveBootstrapping/MulticurveBootstrapping.cpp; retained lines 14793–15309.
- `rateslib:8` — python/rateslib/curves/curves.py; retained lines 1518–4762.
- `rateslib:6` — python/rateslib/curves/rs.py; retained lines 700–858.
- `financepy:38` — examples/scripts/credit/example_cds_curve.py; retained lines 12329–12927.
- `financepy:37` — examples/scripts/rates/example_ois_curve.py; retained lines 11610–12316.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `quantlib:26` — Examples/MulticurveBootstrapping/CMakeLists.txt.
