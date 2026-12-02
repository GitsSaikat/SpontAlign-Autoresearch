# Documented scope

measure how truncation, model reduction, and solver errors affect claimed QKD bounds.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `openqkdsecurity-0028` — 4.2 Diagnosing Common Problems; retained lines 1794–3244.
- `sequence-0595` — density_partial_trace(state: tuple[tuple[complex]], indices: tuple[int], num_systems: int, truncation: int=1) -> np.ndarray; retained lines 10676–10690.
- `sequence-0598` — pretty_ket(vector, precision: int=4, tolerance: float=EPSILON) -> str; retained lines 10715–10731.
- `sequence-0593` — measure_entangled_state_with_cache_fock_density(state: tuple[tuple[complex]], system_index: int, num_systems: int, povms: tuple[tuple[tuple[complex]]], truncation: int=1) -> tuple[list[np.ndarray], list[float]]; retained lines 10626–10645.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qosst-1205` — FrequencyCutoffToneUpdater.number_of_rounds(self) -> int.
- `qosst-1206` — FrequencyCutoffToneUpdater.update(self) -> Dict.
- `qosst-1207` — FrequencyCutoffToneUpdater.name(self) -> str.
