# Documented scope

make table types and scientific semantics explicit.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pandera-0005` — docs/source/dataframe_schemas.md; retained lines 1486–2356.
- `pandera-0004` — docs/source/dataframe_models.md; retained lines 534–1476.
- `pyarrow-0006` — docs/source/python/dataset.rst; retained lines 4078–4944.
- `pyarrow-0008` — docs/source/python/pandas.rst; retained lines 5426–5964.
- `pydantic-0007` — docs/concepts/models.md; retained lines 472–2323.
- `pydantic-0008` — docs/concepts/serialization.md; retained lines 2333–3302.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
