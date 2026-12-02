# Documented scope

study frequency, severity and aggregate insurance losses.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `actuar:5` — man/aggregateDist.Rd; retained lines 5324–5622.
- `actuar:7` — R/aggregateDist.R; retained lines 5697–5923.
- `chainladder_python:7` — chainladder/core/triangle.py; retained lines 2153–4734.
- `chainladder_python:11` — chainladder/development/glm.py; retained lines 6397–6662.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
