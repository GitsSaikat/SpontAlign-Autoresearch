# Documented scope

select task-supported tools from the supplied source collections.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `datasets-0005` — src/datasets/features/features.py; retained lines 741–1594.
- `datasets-0007` — src/datasets/splits.py; retained lines 1739–2052.
- `nemo_data_designer-0005` — packages/data-designer-config/src/data_designer/config/sampler_params.py; retained lines 1037–1299.
- `nemo_data_designer-0003` — docs/assets/recipes/code_generation/text_to_sql.py; retained lines 479–813.
- `evaluate-0004` — src/evaluate/loading.py; retained lines 528–854.
- `evaluate-0003` — src/evaluate/evaluator/base.py; retained lines 331–519.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
