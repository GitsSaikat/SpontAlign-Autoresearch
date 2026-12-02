# Documented scope

combine sampled fields and generated text under a coherent record schema.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `nemo_data_designer-0003` — docs/assets/recipes/code_generation/text_to_sql.py; retained lines 479–813.
- `nemo_data_designer-0005` — packages/data-designer-config/src/data_designer/config/sampler_params.py; retained lines 1037–1299.
- `distilabel-0010` — docs/sections/how_to_guides/advanced/structured_generation.md; retained lines 654–881.
- `distilabel-0017` — src/distilabel/utils/template.py; retained lines 1631–1994.
- `pydantic-0007` — docs/concepts/models.md; retained lines 472–2323.
- `pydantic-0010` — docs/concepts/unions.md; retained lines 3502–4123.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
