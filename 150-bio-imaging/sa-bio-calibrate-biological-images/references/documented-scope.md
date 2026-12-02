# Documented scope

preserve quantitative biological meaning through image processing.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `scikit_image:80` — doc/examples/color_exposure/plot_tinting_grayscale_images.py; retained lines 6041–6199.
- `scikit_image:50` — doc/examples/applications/plot_3d_image_processing.py; retained lines 9822–10153.
- `napari:12` — docs/tutorials/cell_tracking.md; retained lines 3572–3911.
- `numpy:8` — doc/source/user/basics.broadcasting.rst; retained lines 76–399.
- `numpy:12` — doc/source/reference/random/c-api.rst; retained lines 833–1031.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
