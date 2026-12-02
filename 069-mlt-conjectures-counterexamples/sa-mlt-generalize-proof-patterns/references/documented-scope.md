# Documented scope

turn a special-case proof into a justified reusable mathematical lemma.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `lean-0008` — https://lean-lang.org/theorem_proving_in_lean4/Type-Classes/; retained lines 8017–9104.
- `leansearchclient-0001` — README.md; retained lines 27–129.
- `mathlib-0012` — Mathlib/Analysis/Normed/Module/Basic.lean; retained lines 6636–7444.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
