# Documented scope

find small datasets that distinguish competing verification or analysis claims.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `hypothesis-0009` — hypothesis/src/hypothesis/stateful.py; retained lines 1868–2062.
- `hypothesis-0006` — hypothesis/src/hypothesis/_settings.py; retained lines 780–1241.
- `simstudy-0010` — vignettes/simstudy.Rmd; retained lines 607–1125.
- `simstudy-0006` — man/genCorGen.Rd; retained lines 315–406.
- `jsonschema-0005` — docs/referencing.rst; retained lines 664–1053.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `jsonschema-0004` — docs/errors.rst.
