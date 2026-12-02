# Documented scope

distinguish electrochemical explanations from transport and measurement artifacts.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pybamm:9` — docs/source/examples/notebooks/models/coupled-degradation.ipynb; retained lines 40–246.
- `pybamm:13` — docs/source/examples/notebooks/models/Validating_mechanical_models_Enertech_DFN.ipynb; retained lines 247–593.
- `cantera:15` — interfaces/cython/cantera/transport.py; retained lines 9867–10588.
- `cantera:8` — interfaces/cython/cantera/reaction.py; retained lines 10589–12763.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `impedance:5` — docs/source/validation.rst.
- `impedance:9` — docs/source/fitting.rst.
