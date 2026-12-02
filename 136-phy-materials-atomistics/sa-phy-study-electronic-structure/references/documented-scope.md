# Documented scope

compare electronic-structure predictions under controlled approximation and convergence.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `quantum_espresso:32` — PP/Doc/INPUT_BANDS.def; retained lines 7601–7771.
- `quantum_espresso:22` — PW/examples/example01/reference/si.scf.cg.out; retained lines 941–1253.
- `gpaw:20` — gpaw/test/sjm/test_scf.py; retained lines 3710–3729.
- `ase:23` — doc/ase/neb.rst; retained lines 2269–2574.
- `ase:12` — doc/ase/optimize.rst; retained lines 1078–1714.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `gpaw:19` — doc/documentation/dscf/co.py.
