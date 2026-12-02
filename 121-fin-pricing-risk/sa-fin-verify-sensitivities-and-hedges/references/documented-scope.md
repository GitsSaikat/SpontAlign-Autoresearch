# Documented scope

test financial risk sensitivities and hedge behavior.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `quantlib:41` — ql/option.hpp; retained lines 19932–20046.
- `quantlib:23` — test-suite/fxforward.cpp; retained lines 13972–14432.
- `rateslib:9` — python/rateslib/solver.py; retained lines 4775–7331.
- `rateslib:27` — python/rateslib/instruments/protocols/sensitivities.py; retained lines 16524–16854.
- `ore:4` — Docs/userguide.pdf; retained lines 180–17168.
- `ore:53` — OREAnalytics/orea/engine/xvaenginecg.hpp; retained lines 46707–47077.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
