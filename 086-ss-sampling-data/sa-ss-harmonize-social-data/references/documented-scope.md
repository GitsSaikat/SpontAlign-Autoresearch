# Documented scope

assemble comparable social indicators and population data.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `eurostat-0008` — man/get_eurostat.Rd; retained lines 610–1017.
- `eurostat-0011` — man/search_eurostat.Rd; retained lines 1301–1641.
- `WDI-0003` — man/WDI.Rd; retained lines 251–338.
- `WDI-0005` — man/WDIsearch.Rd; retained lines 378–504.
- `tidycensus-0006` — man/load_variables.Rd; retained lines 385–447.
- `tidycensus-0004` — man/get_acs.Rd; retained lines 118–284.
- `rdhs-0005` — man/dhs_data.Rd; retained lines 484–657.
- `rdhs-0007` — man/dhs_surveys.Rd; retained lines 699–848.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
