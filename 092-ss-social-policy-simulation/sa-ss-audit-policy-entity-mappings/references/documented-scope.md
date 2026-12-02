# Documented scope

verify household and tax-unit identities in policy analysis.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `policyengine_us-0003` — policyengine_us/variables/household/demographic/identifiers/tax_unit_id.py; retained lines 716–845.
- `policyengine_us-0002` — policyengine_us/variables/household/demographic/household/household_size.py; retained lines 696–706.
- `openfisca-0004` — source/coding-the-legislation/legislation_parameters.md; retained lines 828–1179.
- `openfisca-0006` — source/installation/install-country-package.md; retained lines 1272–1298.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
