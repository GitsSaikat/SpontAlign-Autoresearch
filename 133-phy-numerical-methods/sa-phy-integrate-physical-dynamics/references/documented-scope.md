# Documented scope

choose and validate time integration for physical systems.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scipy:12` — scipy/integrate/_ivp/tests/test_rk.py; retained lines 7262–7314.
- `scipy:30` — doc/source/tutorial/signal.rst; retained lines 300–2539.
- `petsc_petsc4py:30` — src/binding/petsc4py/demo/legacy/ode/orego.py; retained lines 43–187.
- `petsc_petsc4py:31` — src/binding/petsc4py/demo/legacy/ode/rober.py; retained lines 1334–1446.
- `rebound:13` — docs/simulationarchive.md; retained lines 2217–2332.
- `rebound:10` — docs/collisions.md; retained lines 2560–2815.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
