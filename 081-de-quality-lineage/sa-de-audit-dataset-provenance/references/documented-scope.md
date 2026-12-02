# Documented scope

establish where research data came from and which versions can actually be reproduced.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `openlineage-0002` — website/docs/client/python/configuration.md; retained lines 32–2314.
- `pyiceberg-0001` — mkdocs/docs/api.md; retained lines 21–2400.
- `fsspec-0001` — docs/source/features.rst; retained lines 21–493.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
