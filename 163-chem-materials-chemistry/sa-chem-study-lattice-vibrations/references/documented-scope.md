# Documented scope

interpret solid-state vibrational predictions with controlled numerical error.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `phonopy:25` — example/SiO2-CP2K-xyz/gen_supercell_xyz.py; retained lines 2601–2792.
- `phonopy:3` — example/Si-QE/supercell-001.out; retained lines 3395–4560.
- `quantum_espresso:5` — PW/Doc/INPUT_PW.def; retained lines 353–6061.
- `quantum_espresso:4` — PHonon/Doc/INPUT_PH.def; retained lines 6062–6988.
- `cp2k:22` — docs/methods/sampling/molecular_dynamics.md; retained lines 4428–4807.
- `cp2k:35` — docs/methods/dft/hartree-fock/ri_kpoints.md; retained lines 1608–1876.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
