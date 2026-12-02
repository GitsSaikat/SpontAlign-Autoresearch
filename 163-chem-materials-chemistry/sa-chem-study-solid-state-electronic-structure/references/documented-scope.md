# Documented scope

compare periodic chemical predictions with matched numerical and physical assumptions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `cp2k:35` — docs/methods/dft/hartree-fock/ri_kpoints.md; retained lines 1608–1876.
- `cp2k:10` — docs/methods/dft/cutoff.md; retained lines 3078–3763.
- `quantum_espresso:5` — PW/Doc/INPUT_PW.def; retained lines 353–6061.
- `quantum_espresso:4` — PHonon/Doc/INPUT_PH.def; retained lines 6062–6988.
- `pyscf:38` — source/user/pbc/dft-settings.md; retained lines 9841–10285.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pyscf:40` — source/user/pbc.rst.
