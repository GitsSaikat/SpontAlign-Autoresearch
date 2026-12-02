# Documented scope

derive and test physical invariants and selection rules.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sympy:7` — doc/src/guides/assumptions.rst; retained lines 6158–7589.
- `sympy:13` — doc/src/tutorials/intro-tutorial/calculus.rst; retained lines 3114–3559.
- `quspin:7` — docs/modules/quspin/operators/hamiltonian_core.html; retained lines 491–3855.
- `qutip:13` — doc/guide/dynamics/dynamics-master.rst; retained lines 111–469.
- `qutip:5` — doc/guide/guide-states.rst; retained lines 470–2154.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `quspin:5` — docs/examples/user-basis_example0.html.
