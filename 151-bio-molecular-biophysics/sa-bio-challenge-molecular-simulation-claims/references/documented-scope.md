# Documented scope

separate numerical sampling evidence from biological mechanism.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `openmm:23` — docs-source/usersguide/application/02_running_sims.rst; retained lines 261–1942.
- `openmm:27` — docs-source/usersguide/library/07_testing_validation.rst; retained lines 3764–3945.
- `mdanalysis:44` — doc/source/trajectories/transformations.rst; retained lines 2640–2769.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `mdanalysis:34` — doc/source/formats/topology.rst.
- `deepchem:11` — docs/source/api_reference/models.rst.
- `deepchem:37` — docs/source/api_reference/model_cheatsheet.rst.
