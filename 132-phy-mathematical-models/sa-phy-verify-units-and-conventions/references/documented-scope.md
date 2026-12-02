# Documented scope

prevent dimensional, sign and normalization errors in physics.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pint:13` — docs/user/angular_frequency.rst; retained lines 517–618.
- `pint:4` — docs/user/quantity-to.rst; retained lines 49–390.
- `astropy:34` — docs/modeling/units.rst; retained lines 3021–3257.
- `astropy:9` — docs/units/constants_versions.rst; retained lines 2972–3020.
- `numpy:12` — doc/source/user/basics.broadcasting.rst; retained lines 2501–2824.
- `numpy:24` — numpy/_core/tests/test_casting_floatingpoint_errors.py; retained lines 3266–3441.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
