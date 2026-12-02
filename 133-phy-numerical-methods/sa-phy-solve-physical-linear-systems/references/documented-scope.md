# Documented scope

solve discretized physical equations with justified numerical diagnostics.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `petsc_petsc4py:9` — src/binding/petsc4py/demo/legacy/bratu2d/bratu2d.py; retained lines 1447–1549.
- `petsc_petsc4py:41` — src/binding/petsc4py/demo/legacy/petsc-examples/ksp/ex23.py; retained lines 2533–2733.
- `scipy:21` — doc/source/tutorial/sparse.rst; retained lines 5072–5303.
- `scipy:44` — doc/source/tutorial/examples/newton_krylov_preconditioning.py; retained lines 3694–3796.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
