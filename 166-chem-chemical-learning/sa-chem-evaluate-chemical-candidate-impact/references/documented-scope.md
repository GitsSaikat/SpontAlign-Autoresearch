# Documented scope

compare chemical candidates using measured usefulness and human/environmental consequences.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pandas:5` — pandas/core/reshape/merge.py; retained lines 5089–8497.
- `botorch:16` — tutorials/multi_objective_bo/multi_objective_bo.ipynb; retained lines 1243–2406.
- `botorch:28` — docs/objectives.md; retained lines 34–119.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pandas:8` — doc/source/reference/groupby.rst.
- `thermo:9` — docs/thermo.flash.rst.
- `thermo:3` — docs/thermo.eos.rst.
