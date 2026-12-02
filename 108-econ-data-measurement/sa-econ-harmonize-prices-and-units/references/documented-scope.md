# Documented scope

make economic quantities comparable without changing their meaning.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `WDI-0003` — man/WDI.Rd; retained lines 253–345.
- `WDI-0004` — man/WDIcache.Rd; retained lines 351–376.
- `eurostat-0008` — man/get_eurostat.Rd; retained lines 617–1029.
- `eurostat-0010` — man/label_eurostat.Rd; retained lines 1161–1305.
- `marginaleffects-0004` — man/comparisons.Rd; retained lines 263–1053.
- `marginaleffects-0006` — man/get_vcov.Rd; retained lines 1197–1363.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
