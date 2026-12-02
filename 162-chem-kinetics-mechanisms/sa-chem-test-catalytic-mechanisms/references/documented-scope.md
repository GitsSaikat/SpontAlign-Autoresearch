# Documented scope

evaluate catalytic explanations beyond activity or fitted rate trends.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `cantera:6` — doc/sphinx/yaml/reactions.md; retained lines 496–1424.
- `cantera:8` — interfaces/cython/cantera/reaction.py; retained lines 10589–12763.
- `rmg_py:8` — rmgpy/reaction.py; retained lines 38770–40694.
- `pyscf:34` — source/user/scf.rst; retained lines 607–1076.
- `pyscf:41` — source/user/pbcgto.md; retained lines 9522–9840.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `rmg_py:6` — documentation/source/reference/pdep/reaction.rst.
