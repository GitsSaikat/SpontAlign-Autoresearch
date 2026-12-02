# Documented scope

define biological assumptions and constraints for metabolic analysis.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `cobrapy:6` — documentation_builder/constraints_objectives.ipynb; retained lines 756–994.
- `cobrapy:14` — src/cobra/sampling/hr_sampler.py; retained lines 1379–1964.
- `pandas:21` — doc/source/user_guide/groupby.rst; retained lines 10499–12255.
- `pandas:17` — doc/source/user_guide/missing_data.rst; retained lines 7867–8630.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
