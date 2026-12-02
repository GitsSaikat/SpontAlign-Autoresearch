# Documented scope

challenge inferred regulatory or metabolic networks with discriminating evidence.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `cobrapy:4` — src/cobra/flux_analysis/moma.py; retained lines 2424–2599.
- `cobrapy:5` — src/cobra/flux_analysis/room.py; retained lines 2247–2423.
- `decoupler:4` — src/decoupler/pl/_network.py; retained lines 587–930.
- `decoupler:6` — src/decoupler/_skills/data/references/resources.md; retained lines 46–137.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pysb:5` — doc/modules/simulator.rst.
- `pysb:10` — doc/modules/modeltests.rst.
