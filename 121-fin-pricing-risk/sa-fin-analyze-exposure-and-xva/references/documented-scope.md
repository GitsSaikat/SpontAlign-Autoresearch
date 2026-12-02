# Documented scope

study counterparty exposure and XVA under explicit contracts and scenarios.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `ore:4` — Docs/userguide.pdf; retained lines 180–17168.
- `ore:54` — Docs/UserGuide/parameterisation/stressconfig.tex; retained lines 47090–47324.
- `quantlib:48` — ql/experimental/credit/cdo.hpp; retained lines 20644–20830.
- `quantlib:4` — ql/time/date.cpp; retained lines 368–1395.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
