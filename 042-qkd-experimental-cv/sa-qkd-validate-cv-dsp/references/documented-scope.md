# Documented scope

test synchronization, phase recovery, and DSP without evaluation leakage.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qosst-1122` — dsp_bob_params(data: np.ndarray, symbol_rate: float, dac_rate: float, adc_rate: float, num_symbols: int, roll_off: float, frequency_shift: float, num_pilots: int, pilots_frequencies: np.ndarray, zc_length: int, zc_root: int, zc_rate: float, shared_clock: bool=False, shared_lo: bool=False, process_subframes: bool=False, subframe_length: int=0, fir_size: int=500, tone_filtering_cutoff: float=10000000.0, abort_clock_recovery: float=0, excl: Optional[List[Tuple[float, float]]]=None, pilot_phase_filtering_size: int=0, num_samples_fbeat_estimation: int=100000, schema: DetectionSchema=SINGLE_POLARISATION_RF_HETERODYNE, debug: bool=False) -> Tuple[Optional[List[np.ndarray]], Optional[SpecialDSPParams], Optional[DSPDebug]]; retained lines 19389–19423.
- `qosst-1125` — _dsp_bob_unshared_clock_shared_lo(data: np.ndarray, symbol_rate: float, dac_rate: float, adc_rate: float, num_symbols: int, roll_off: float, frequency_shift: float, num_pilots: int, pilots_frequencies: np.ndarray, zc_length: int, zc_root: int, zc_rate: float, process_subframes: bool=False, subframe_length: int=0, fir_size: int=500, tone_filtering_cutoff: float=10000000.0, pilot_phase_filtering_size: int=0, schema: DetectionSchema=SINGLE_POLARISATION_RF_HETERODYNE, debug: bool=False) -> Tuple[Optional[List[np.ndarray]], Optional[SpecialDSPParams], Optional[DSPDebug]]; retained lines 19512–19552.
- `qosst-1123` — _dsp_bob_shared_clock_shared_lo(data: np.ndarray, symbol_rate: float, dac_rate: float, adc_rate: float, num_symbols: int, roll_off: float, frequency_shift: float, num_pilots: int, pilots_frequencies: np.ndarray, zc_length: int, zc_root: int, zc_rate: float, process_subframes: bool=False, subframe_length: int=0, fir_size: int=500, tone_filtering_cutoff: float=10000000.0, pilot_phase_filtering_size: int=0, schema: DetectionSchema=SINGLE_POLARISATION_RF_HETERODYNE, debug: bool=False) -> Tuple[Optional[List[np.ndarray]], Optional[SpecialDSPParams], Optional[DSPDebug]]; retained lines 19424–19466.
- `qkdnetsim-0042` — doc/figures/pdfs/sim-functional.pdf; retained lines 1042–1104.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `sequence-0505` — phase_gate(theta: float) -> GateMatrix.
- `sequence-0139` — Background.
- `sequence-0311` — sequence/components/fiber_stretcher.py.
