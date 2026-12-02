# Documented scope

estimate event observables with consistent weights and selections.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `awkward:19` — docs/user-guide/how-to-math-reducing.md; retained lines 988–1256.
- `awkward:16` — docs/user-guide/how-to-create-missing.md; retained lines 131–410.
- `uproot:5` — src/uproot/models/TTree.py; retained lines 341–1317.
- `uproot:7` — src/uproot/writing/interpret.py; retained lines 4071–4392.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `root:9` — tutorials/roofit/roofit/rf403_weightedevts.C.
- `root:14` — tutorials/hist/histv7/hist101_RDataFrame_Hist.C.
