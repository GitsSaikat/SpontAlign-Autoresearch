# Documented scope

maintain event meaning through nested arrays and ROOT interoperability.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `uproot:6` — src/uproot/models/TBranch.py; retained lines 4393–5271.
- `uproot:5` — src/uproot/models/TTree.py; retained lines 341–1317.
- `awkward:26` — docs/user-guide/how-to-create-arraybuilder.md; retained lines 2311–2767.
- `awkward:21` — docs/user-guide/how-to-create-records.md; retained lines 1884–2310.
- `root:5` — tutorials/analysis/dataframe/df001_introduction.py; retained lines 945–1069.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `root:10` — tree/ntuple/doc/SoA.md.
