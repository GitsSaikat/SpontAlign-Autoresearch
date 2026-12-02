# Documented scope

reconstruct a published ML theorem or numerical analysis before extending it.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `formalml-0004` — rocq/CertRL/README.md; retained lines 102–128.
- `pepit-0005` — README.md; retained lines 2452–3085.
- `lean-0001` — https://lean-lang.org/theorem_proving_in_lean4/Dependent-Type-Theory/; retained lines 27–1690.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
