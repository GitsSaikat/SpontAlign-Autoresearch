# Documented scope

formulate and investigate expressivity or approximation guarantees with correct target norms.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `isabelle_afp-0002` — https://isa-afp.org/entries/Sigmoid_Universal_Approximation.html; retained lines 53–100.
- `mathlib-0006` — Mathlib/Analysis/Calculus/Gradient/Basic.lean; retained lines 2411–2814.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
