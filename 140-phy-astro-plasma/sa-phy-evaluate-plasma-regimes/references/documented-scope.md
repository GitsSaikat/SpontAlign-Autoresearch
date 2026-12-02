# Documented scope

use plasma formulas under explicit physical validity conditions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `plasmapy:12` — src/plasmapy/dispersion/analytical/stix_.py; retained lines 3294–3585.
- `plasmapy:15` — src/plasmapy/diagnostics/thomson.py; retained lines 3586–4607.
- `pint:13` — docs/user/angular_frequency.rst; retained lines 517–618.
- `pint:4` — docs/user/quantity-to.rst; retained lines 49–390.
- `astropy:34` — docs/modeling/units.rst; retained lines 3021–3257.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `astropy:35` — docs/modeling/example-fitting-line.rst.
