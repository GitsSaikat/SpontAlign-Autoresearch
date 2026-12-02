# Documented scope

test how source and detector imperfections change QKD conclusions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tno_qkd_key_rate-0134` — Detector.__init__(self, name: str, jitter_source: float, jitter_detector: float, dead_time: float, detection_window: float, efficiency_system: float, polarization_drift: float=DEFAULT_POLARIZATION_DRIFT, error_detector: float=DEFAULT_ERROR_DETECTOR, dark_count_frequency: float | None=None, dark_count_rate: float | None=None, detection_frequency: float | None=None, interval: float | None=None, efficiency_detector: float | None=None, efficiency_party: float | None=None) -> None; retained lines 1707–1743.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qosst-1103` — Bob.save_electronic_shot_noise_data(self, detector: str='', power: Optional[float]=None, comment: str='') -> None.
- `tno_qkd_key_rate-0136` — Detector.customise(self, name: str | None=None, jitter_source: float | None=None, jitter_detector: float | None=None, dead_time: float | None=None, detection_window: float | None=None, efficiency_system: float | None=None, polarization_drift: float | None=None, error_detector: float | None=None, dark_count_frequency: float | None=None, dark_count_rate: float | None=None, detection_frequency: float | None=None, interval: float | None=None, efficiency_detector: float | None=None, efficiency_party: float | None=None) -> Detector.
- `qosst-1108` — ElectronicNoise.__init__(self, data: List[np.ndarray], detector: Optional[str]=None, comment: Optional[str]=None) -> None.
- `qosst-1110` — ElectronicShotNoise.__init__(self, data: List[np.ndarray], detector: Optional[str]=None, power: Optional[float]=None, comment: Optional[str]=None) -> None.
- `sequence-0307` — QSDetectorFockInterference.get_photon_times(self) -> list[list[int]].
- `sequence-0309` — FockDetector.get(self, photon: Photon=None, **kwargs) -> None.
