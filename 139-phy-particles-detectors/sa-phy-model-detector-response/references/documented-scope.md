# Documented scope

connect particle-level simulation to measured detector observables.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `geant4:62` — /documentation/pipelines/master/bfad_html/ForApplicationDevelopers/Detector/commandScore.html; retained lines 5522–5849.
- `geant4:53` — /documentation/pipelines/master/bfad_html/ForApplicationDevelopers/Detector/Geometry/geomNav.html; retained lines 6233–6702.
- `root:18` — tutorials/roofit/roostats/IntervalExamples.C; retained lines 55–256.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `root:14` — tutorials/hist/histv7/hist101_RDataFrame_Hist.C.
