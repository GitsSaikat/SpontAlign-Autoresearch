# Documented scope

investigate which solution an optimization procedure selects beyond minimizing its objective.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `mathlib-0006` — Mathlib/Analysis/Calculus/Gradient/Basic.lean; retained lines 2411–2814.
- `scilean-0006` — doc/literate/differentiation_in_scilean.lean; retained lines 612–1296.
- `sympy-0001` — https://docs.sympy.org/latest/guides/assumptions.html; retained lines 27–1409.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
