# Documented scope

preserve measurement meaning in proteomic and metabolomic inputs.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyopenms:20` — src/openms/include/OpenMS/KERNEL/MSChromatogram.h; retained lines 4279–4798.
- `pyopenms:21` — src/openms/include/OpenMS/KERNEL/ChromatogramPeak.h; retained lines 3170–3427.
- `pandas:21` — doc/source/user_guide/groupby.rst; retained lines 10499–12255.
- `pandas:17` — doc/source/user_guide/missing_data.rst; retained lines 7867–8630.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
