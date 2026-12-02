# Documented scope

align chemical measurements with sample and condition metadata.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pandas:5` — pandas/core/reshape/merge.py; retained lines 5089–8497.
- `numpy:7` — doc/source/user/basics.broadcasting.rst; retained lines 271–593.
- `numpy:10` — doc/source/reference/random/c-api.rst; retained lines 72–270.
- `cclib:4` — doc/sphinx/attributes.py; retained lines 42–153.
- `cclib:3` — cclib/parser/data.py; retained lines 215–687.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pandas:8` — doc/source/reference/groupby.rst.
