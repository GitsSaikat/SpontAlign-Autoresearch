# Documented scope

identify which hypotheses and constants are necessary for a proposed ML theorem.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pepit-0009` — PEPit/examples/unconstrained_convex_minimization/proximal_point.py; retained lines 3269–3406.
- `sympy-0001` — https://docs.sympy.org/latest/guides/assumptions.html; retained lines 27–1409.
- `isabelle_afp-0003` — src/Doc/Nitpick/document/root.tex; retained lines 108–2860.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
