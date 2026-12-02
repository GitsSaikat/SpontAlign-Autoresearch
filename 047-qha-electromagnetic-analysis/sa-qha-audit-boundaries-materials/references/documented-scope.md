# Documented scope

test whether electromagnetic boundary and material choices preserve the intended device physics.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qtcad-0463` — 1.4.6. Specifying physical regions and boundaries; retained lines 29141–29206.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `meep-0256` — What is a Good Rule of Thumb for the PML thickness?.
- `palace-0038` — [Superconductor](#config-boundaries-superconductor).
- `meep-0036` — Floating-Point Precision of the Fields and Materials Arrays.
- `qtcad-0276` — Perfect electric conductor boundaries ([`API reference`](https://docs.nanoacademic.com/qtcad/API_reference/qtcad.device.device/#qtcad.device.device.Device.new_pec_bnd "qtcad.device.device.Device.new_pec_bnd")).
- `palace-0203` — [Interior boundaries](#Interior-boundaries).
- `gdsfactory-1723` — Background materials.
