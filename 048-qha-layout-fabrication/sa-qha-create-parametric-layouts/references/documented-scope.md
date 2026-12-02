# Documented scope

translate a device hypothesis into reproducible parameterized layout geometry.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `kqcircuits-0362` — Ports; retained lines 15363–15412.
- `gdsfactory-1816` — Add ports from pins; retained lines 41561–41953.
- `kqcircuits-0099` — kqcircuits.masks.mask\_export; retained lines 5593–5638.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `gdsfactory-1814` — Importing a PDK from GDS Files.
- `meep-0323` — Importing a GDS Layer using a Tuple.
- `palace-0161` — [Controlling inactive ports](#Controlling-inactive-ports).
- `meep-0141` — Does Meep support importing GDS files?.
