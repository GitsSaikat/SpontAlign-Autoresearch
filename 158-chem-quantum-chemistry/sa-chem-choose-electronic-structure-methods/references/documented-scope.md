# Documented scope

select quantum-chemical approximations matched to the scientific claim.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyscf:37` — source/user/dft.rst; retained lines 1301–1530.
- `pyscf:39` — source/user/cc.rst; retained lines 1077–1300.
- `basis_set_exchange:3` — basis_set_exchange/api.py; retained lines 512–1292.
- `basis_set_exchange:11` — basis_set_exchange/references.py; retained lines 1293–1458.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `psi4:5` — doc/sphinxman/source/basissets.rst.
- `psi4:21` — samples/basis-ecp/input.dat.
