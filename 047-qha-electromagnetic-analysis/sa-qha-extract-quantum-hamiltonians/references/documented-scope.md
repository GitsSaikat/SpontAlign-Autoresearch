# Documented scope

convert electromagnetic modes into a validated superconducting Hamiltonian.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyepr-0139` — The quantum Hamiltonian and its diagonalization; retained lines 10107–10138.
- `qtcad-0251` — Energy-participation ratio and zero-point fluctuations; retained lines 19930–20008.
- `qtcad-0249` — Hamiltonian expansion; retained lines 19743–19780.
- `scqubits-0232` — Calculational methods related to Hamiltonian and energy spectra; retained lines 20503–20511.
- `scqubits-0238` — Calculational methods related to Hamiltonian and energy spectra; retained lines 20616–20624.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pyepr-0140` — Interpreting the Hamiltonian results.
- `qutip-0500` — Example: Constructing composite Hamiltonians.
