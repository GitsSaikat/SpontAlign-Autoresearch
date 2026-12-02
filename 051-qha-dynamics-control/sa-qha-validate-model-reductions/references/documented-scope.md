# Documented scope

check effective Hamiltonian, mode truncation and surrogate reductions against retained physics.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyepr-0139` — The quantum Hamiltonian and its diagonalization; retained lines 10107–10138.
- `qtcad-0349` — Many-body Hamiltonian for holes; retained lines 24762–24805.
- `qtcad-0405` — Calculating bulk band structures and density-of-states effective masses; retained lines 26939–26988.
- `pyepr-0018` — pyEPR.calcs.hamiltonian module; retained lines 4382–4488.
- `scqubits-0232` — Calculational methods related to Hamiltonian and energy spectra; retained lines 20503–20511.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `scqubits-0066` — Obtaining the Hamiltonian.
- `qutip-0500` — Example: Constructing composite Hamiltonians.
