# Documented scope

use approximate electronic methods within verified chemical regimes.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `xtb:6` — src/freq/io.f90; retained lines 2182–2689.
- `tblite:6` — doc/spec/parameter.rst; retained lines 861–1266.
- `ase:11` — doc/ase/optimize.rst; retained lines 884–1519.
- `ase:15` — doc/ase/neb.rst; retained lines 1520–1824.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `xtb:9` — source/optimization.rst.
- `tblite:3` — doc/spec/hamiltonian.rst.
