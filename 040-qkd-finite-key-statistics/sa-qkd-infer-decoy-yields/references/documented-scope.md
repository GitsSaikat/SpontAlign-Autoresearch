# Documented scope

bound single-photon yields and errors from finite decoy observations.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tno_qkd_key_rate-0165` — BB84AsymptoticKeyRateEstimate.__init__(self, detector: Detector, number_of_decoy: int=2, **kwargs: Any) -> None; retained lines 2180–2189.
- `sequence-0820` — build_linear(nodes: int, length: float=10.0, attenuation: float=0.0002) -> nx.Graph; retained lines 14040–14051.
- `tno_qkd_key_rate-0169` — BB84FiniteKeyRateEstimate.__init__(self, detector: Detector, number_of_pulses: int=int(1000000000000.0), number_of_decoy: int=2, **kwargs: Any) -> None; retained lines 2234–2244.
- `qosst-1395` — linear_range(start: float, stop: float, num_points: int) -> List[float]; retained lines 25288–25301.
- `openqkdsecurity-0033` — Current Status; retained lines 3321–3334.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `tno_qkd_key_rate-0154` — lower_bound_matrix_gain(max_num_photons: int, mus: ArrayLike) -> NDArray[np.float64].
- `qosst-0185` — Alice.
