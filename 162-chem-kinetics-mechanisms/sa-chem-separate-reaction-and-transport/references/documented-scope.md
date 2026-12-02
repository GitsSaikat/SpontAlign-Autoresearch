# Documented scope

test whether observed chemical rates reflect intrinsic kinetics or transport.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `cantera:11` — samples/python/reactors/pfr.py; retained lines 3084–3254.
- `scipy:8` — doc/source/tutorial/integrate.rst; retained lines 4312–5099.
- `scipy:9` — scipy/integrate/_bvp.py; retained lines 5158–6330.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `cantera:13` — doc/sphinx/matlab/transport.rst.
