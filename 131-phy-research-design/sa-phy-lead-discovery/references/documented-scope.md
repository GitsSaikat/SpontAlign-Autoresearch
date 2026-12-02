# Documented scope

investigate a physical question through a bounded scientific cycle.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scipy:21` — doc/source/tutorial/sparse.rst; retained lines 5072–5303.
- `scipy:12` — scipy/integrate/_ivp/tests/test_rk.py; retained lines 7262–7314.
- `sympy:13` — doc/src/tutorials/intro-tutorial/calculus.rst; retained lines 3114–3559.
- `sympy:7` — doc/src/guides/assumptions.rst; retained lines 6158–7589.
- `qutip:13` — doc/guide/dynamics/dynamics-master.rst; retained lines 111–469.
- `qutip:5` — doc/guide/guide-states.rst; retained lines 470–2154.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
