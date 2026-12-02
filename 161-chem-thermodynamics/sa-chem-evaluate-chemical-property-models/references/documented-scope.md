# Documented scope

calculate chemical properties with transparent provenance and validity ranges.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `chemicals:10` — chemicals/viscosity.py; retained lines 3007–6231.
- `chemicals:8` — chemicals/heat_capacity.py; retained lines 6232–9418.
- `thermo:8` — thermo/mixture.py; retained lines 2504–5921.
- `thermo:4` — thermo/eos.py; retained lines 5922–16787.
- `coolprop:5` — Web/fluid_properties/IF97.rst; retained lines 1247–1577.
- `coolprop:9` — Web/fluid_properties/Mixtures.rst; retained lines 1578–2116.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
