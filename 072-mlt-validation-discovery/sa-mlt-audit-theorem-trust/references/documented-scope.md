# Documented scope

verify that a formal or computer-assisted result supports the intended ML scientific statement.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `lean-0009` — https://lean-lang.org/theorem_proving_in_lean4/Axioms-and-Computation/; retained lines 9112–9961.
- `mathlib-0002` — lakefile.lean; retained lines 38–262.
- `isabelle_afp-0003` — src/Doc/Nitpick/document/root.tex; retained lines 108–2860.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
