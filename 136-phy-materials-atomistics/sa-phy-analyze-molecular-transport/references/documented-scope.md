# Documented scope

extract dynamical correlations and transport observables from trajectories.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `lammps:19` — doc/src/compute.rst; retained lines 5534–5928.
- `scipy:30` — doc/source/tutorial/signal.rst; retained lines 300–2539.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `mdanalysis:14` — package/doc/sphinx/source/documentation_pages/analysis/diffusionmap.rst.
- `mdanalysis:12` — package/doc/sphinx/source/documentation_pages/lib/correlations.rst.
- `lammps:22` — doc/src/restart.rst.
- `scipy:54` — doc/source/tutorial/examples/signal_SpectralAnalysis_SpectralLeakageWindows.py.
