# Documented scope

link physical quantities to apparatus and traceable calibration.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyvisa:9` — docs/source/advanced/backends.rst; retained lines 128–339.
- `pint:4` — docs/user/quantity-to.rst; retained lines 49–390.
- `lmfit:10` — doc/model.rst; retained lines 1350–2768.
- `lmfit:8` — doc/constraints.rst; retained lines 1124–1349.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pyvisa:14` — docs/source/substitutions.sub.
- `pint:7` — docs/ecosystem.rst.
