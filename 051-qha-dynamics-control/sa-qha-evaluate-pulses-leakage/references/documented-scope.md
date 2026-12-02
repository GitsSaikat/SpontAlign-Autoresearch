# Documented scope

assess hardware control beyond an ideal two-level target.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qutip-0403` — Working with pulses; retained lines 25704–25734.
- `qtcad-0336` — Relevant measures of performance; retained lines 24062–24107.
- `scqubits-0232` — Calculational methods related to Hamiltonian and energy spectra; retained lines 20503–20511.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qutip-0255` — Pulse level description of quantum circuits.
- `pyepr-0140` — Interpreting the Hamiltonian results.
- `meep-0118` — Is a narrow-bandwidth Gaussian pulse considered the same as a continuous-wave (CW) source?.
- `meep-0119` — How do I create a chirped pulse?.
