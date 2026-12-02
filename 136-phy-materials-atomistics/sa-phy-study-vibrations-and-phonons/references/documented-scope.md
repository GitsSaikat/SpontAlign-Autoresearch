# Documented scope

investigate vibrational spectra and stability with controlled force constants.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `ase:12` — doc/ase/optimize.rst; retained lines 1078–1714.
- `ase:23` — doc/ase/neb.rst; retained lines 2269–2574.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `phonopy:17` — example/Al-Fleur/FORCES.
- `phonopy:5` — example/Al-Fleur/supercell-001.in.
- `quantum_espresso:36` — PHonon/examples/README.
- `quantum_espresso:35` — PP/Doc/INPUT_DOS.def.
