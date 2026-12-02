# Documented scope

carry a broad ML/AI theory question through a bounded conjecture, challenge, proof, and confirmation cycle.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `mathlib-0006` — Mathlib/Analysis/Calculus/Gradient/Basic.lean; retained lines 2411–2814.
- `lean-0002` — https://lean-lang.org/theorem_proving_in_lean4/Propositions-and-Proofs/; retained lines 1698–2585.
- `pepit-0010` — PEPit/examples/unconstrained_convex_minimization/gradient_descent.py; retained lines 3414–3551.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
