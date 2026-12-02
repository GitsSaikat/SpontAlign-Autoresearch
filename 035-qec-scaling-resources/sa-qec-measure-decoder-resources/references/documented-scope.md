# Documented scope

Compare QEC decoding quality, latency, throughput, memory, and hardware requirements.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `sinter-api-0006` — sinter.CompiledDecoder; retained lines 226–242.
- `sinter-api-0035` — sinter.iter_collect; retained lines 1267–1392.
- `sinter-api-0007` — sinter.CompiledDecoder.decode_shots_bit_packed; retained lines 243–285.
- `ldpc-0013` — Code distance; retained lines 198–231.
- `ldpc-0046` — Monte Carlo Simulation (Classical); retained lines 2676–2714.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pymatching-0026` — D.
- `pymatching-0006` — Decoding Stim circuits.
