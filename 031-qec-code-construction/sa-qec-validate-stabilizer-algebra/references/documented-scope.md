# Documented scope

Verify binary symplectic representations, stabilizers, logical operators, and encoded dimension.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `stim-api-0402` — stim.PauliString.to_tableau; retained lines 20662–20711.
- `ldpc-0032` — Mod2 Linear Algebra; retained lines 932–1269.
- `stim-api-0474` — stim.TableauSimulator.do_pauli_string; retained lines 23525–23547.
- `stim-api-0497` — stim.TableauSimulator.reset_x; retained lines 24390–24412.
- `pymatching-0013` — Noisy syndromes; retained lines 591–683.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `ldpc-0019` — Syndrome decoding.
- `ldpc-0002` — Welcome to LDPC’s documentation!.
