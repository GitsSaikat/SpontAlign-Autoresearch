# Documented scope

preserve instrument and market meaning across financial calculations.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `quantlib:8` — ql/time/calendar.hpp; retained lines 2835–3124.
- `rateslib:21` — python/rateslib/instruments/bonds/conventions/accrued.py; retained lines 13879–14105.
- `rateslib:22` — python/rateslib/instruments/bonds/conventions/discounting.py; retained lines 14118–14683.
- `rquantlib:16` — src/calendars.cpp; retained lines 2565–3057.
- `rquantlib:14` — man/Calendars.Rd; retained lines 2056–2295.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `quantlib:7` — ql/time/calendar.cpp.
