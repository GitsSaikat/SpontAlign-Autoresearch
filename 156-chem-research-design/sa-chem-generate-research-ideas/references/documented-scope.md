# Documented scope

develop original chemical questions with feasible refuting tests.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyscf:34` — source/user/scf.rst; retained lines 607–1076.
- `pyscf:49` — source/user/gto.rst; retained lines 1737–2453.
- `cantera:23` — samples/python/kinetics/extract_submechanism.py; retained lines 2553–2671.
- `cantera:27` — samples/python/kinetics/mechanism_reduction.py; retained lines 2672–2805.
- `botorch:4` — tutorials/custom_model/custom_model.ipynb; retained lines 3526–4251.
- `botorch:3` — docs/models.md; retained lines 487–682.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
