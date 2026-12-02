# Documented scope

build Hamiltonians and operators with verified conventions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `quspin:7` — docs/modules/quspin/operators/hamiltonian_core.html; retained lines 491–3855.
- `quspin:9` — src/quspin/operators/hamiltonian_core.py; retained lines 5237–8527.
- `qutip:19` — qutip/core/superoperator.py; retained lines 6865–7471.
- `qutip:8` — qutip/core/operators.py; retained lines 7472–8797.
- `sympy:30` — doc/src/modules/physics/units/examples.rst; retained lines 1924–2054.
- `sympy:7` — doc/src/guides/assumptions.rst; retained lines 6158–7589.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
