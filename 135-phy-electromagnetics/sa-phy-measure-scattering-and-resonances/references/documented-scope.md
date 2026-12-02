# Documented scope

extract electromagnetic observables without normalization artifacts.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `meep:11` — doc/docs/Python_Tutorials/Material_Dispersion.md; retained lines 3605–3816.
- `scuff_em:74` — doc/docs/examples/SiO2Spheres/SiO2Spheres.md; retained lines 2770–2946.
- `scipy:30` — doc/source/tutorial/signal.rst; retained lines 300–2539.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `meep:20` — python/examples/bend-flux.py.
- `scuff_em:69` — doc/docs/examples/SiO2Spheres/Plotter.gp.
- `scipy:54` — doc/source/tutorial/examples/signal_SpectralAnalysis_SpectralLeakageWindows.py.
