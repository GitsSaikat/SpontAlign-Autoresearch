# Documented scope

construct a discrete-variable QKD model with valid decoy and detection assumptions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tno_qkd_key_rate-0165` — BB84AsymptoticKeyRateEstimate.__init__(self, detector: Detector, number_of_decoy: int=2, **kwargs: Any) -> None; retained lines 2180–2189.
- `tno_qkd_key_rate-0169` — BB84FiniteKeyRateEstimate.__init__(self, detector: Detector, number_of_pulses: int=int(1000000000000.0), number_of_decoy: int=2, **kwargs: Any) -> None; retained lines 2234–2244.
- `tno_qkd_key_rate-0153` — compute_gain_and_error_rate(detector: Detector, mu: ArrayLike, attenuation: float) -> tuple[NDArray[np.float64], NDArray[np.float64]]; retained lines 2015–2028.
- `sequence-0672` — class BB84; retained lines 11961–11999.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `sequence-0307` — QSDetectorFockInterference.get_photon_times(self) -> list[list[int]].
- `qosst-1103` — Bob.save_electronic_shot_noise_data(self, detector: str='', power: Optional[float]=None, comment: str='') -> None.
- `sequence-0309` — FockDetector.get(self, photon: Photon=None, **kwargs) -> None.
