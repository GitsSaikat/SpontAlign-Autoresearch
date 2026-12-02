# Documented scope

estimate pricing-model parameters without hiding identification or numerical failures.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `quantlib:51` — ql/models/calibrationhelper.hpp; retained lines 22025–22136.
- `financepy:82` — examples/scripts/credit/example_cds_index_option.py; retained lines 31859–32496.
- `financepy:34` — examples/scripts/credit/example_cds.py; retained lines 8985–10577.
- `rateslib:9` — python/rateslib/solver.py; retained lines 4775–7331.
- `rateslib:8` — python/rateslib/curves/curves.py; retained lines 1518–4762.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `quantlib:50` — ql/models/calibrationhelper.cpp.
