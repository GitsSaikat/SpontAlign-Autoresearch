# Documented scope

interpret time-lapse observations with calibrated tracking and sampling.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `napari:12` — docs/tutorials/cell_tracking.md; retained lines 3572–3911.
- `scikit_image:68` — doc/examples/registration/plot_register_rotation.py; retained lines 10154–10452.
- `scikit_image:69` — doc/examples/registration/plot_register_translation.py; retained lines 2749–2849.
- `scipy:11` — doc/source/tutorial/optimize.rst; retained lines 4885–7039.
- `scipy:24` — scipy/integrate/_ivp/tests/test_rk.py; retained lines 7126–7178.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
