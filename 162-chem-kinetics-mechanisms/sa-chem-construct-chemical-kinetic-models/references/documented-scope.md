# Documented scope

translate reaction hypotheses into balanced and testable kinetic models.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `cantera:6` — doc/sphinx/yaml/reactions.md; retained lines 496–1424.
- `cantera:21` — samples/python/kinetics/custom_reactions.py; retained lines 1512–1700.
- `rmg_py:8` — rmgpy/reaction.py; retained lines 38770–40694.
- `rmg_py:13` — rmgpy/data/thermo.py; retained lines 42598–45705.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
