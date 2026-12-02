# Documented scope

compare many-body ground or excited states with controlled approximation.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `quspin:4` — docs/basis.html; retained lines 3916–4017.
- `tenpy:12` — doc/intro/dmrg-protocol.rst; retained lines 1397–1479.
- `tenpy:14` — tenpy/algorithms/dmrg.py; retained lines 3738–4963.
- `itensors:8` — docs/src/examples/ITensor.md; retained lines 262–828.
- `itensormps:33` — docs/src/tutorials/DMRG.md; retained lines 1190–1325.
- `itensormps:11` — docs/src/examples/DMRG.md; retained lines 262–823.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `quspin:5` — docs/examples/user-basis_example0.html.
- `itensors:7` — docs/src/ITensorType.md.
