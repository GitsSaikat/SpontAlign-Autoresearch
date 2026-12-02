# Documented scope

define physically consistent charge, spin and electronic-state calculations.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyscf:34` — source/user/scf.rst; retained lines 607–1076.
- `pyscf:49` — source/user/gto.rst; retained lines 1737–2453.
- `psi4:8` — doc/sphinxman/source/scf.rst; retained lines 2371–3697.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `psi4:9` — samples/scf1/test.in.
- `orca:12` — pages/14902ad48a4cd02cf4b8736eecdb86a94a6d0ed0566db1a4115f11da497c0440.html.
- `orca:3` — pages/c856ba73d70fbe1e89eda13d33a958c3cf54112773e89b33e4ff739103a8d60f.html.
