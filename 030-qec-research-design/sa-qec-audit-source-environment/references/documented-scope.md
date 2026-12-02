# Documented scope

Resolve QEC API/version conflicts and prepare reproducible local execution.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `stim-0212` — Stim (Development Version) API Reference; retained lines 7927–7932.
- `ldpc-0048` — Sinter Decoders; retained lines 2718–2799.
- `sinter-0002` — Sinter (Development Version) API Reference; retained lines 20–25.
- `stim-0045` — <a name="pypackage.stimcirq.python"></a>Python packaging `stimcirq` with python setup.py; retained lines 833–842.
- `stim-0048` — <a name="pypackage.sinter.python"></a>Python packaging `sinter` with python setup.py; retained lines 853–862.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `ldpc-0007` — Python - Installation from source.
- `pymatching-0004` — Installation.
