# Documented scope

validate CV-QKD normalization and quantify calibration uncertainty.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qosst-1116` — OptimizationResults.__init__(self, configuration: Configuration, num_rep: int, excess_noise_bob: np.ndarray, transmittance: np.ndarray, photon_number: np.ndarray, datetimes: np.ndarray, electronic_noise: np.ndarray, shot_noise: np.ndarray, source_script: str, command_line: str, parameters: Dict) -> None; retained lines 19320–19337.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qosst-1112` — ExcessNoiseResults.__init__(self, configuration: Configuration, num_rep: int, excess_noise_bob: np.ndarray, transmittance: np.ndarray, photon_number: np.ndarray, datetimes: np.ndarray, electronic_noise: np.ndarray, shot_noise: np.ndarray, source_script: str, command_line: str) -> None.
- `qosst-1114` — TransmittanceResults.__init__(self, configuration: Configuration, num_rep: int, excess_noise_bob: np.ndarray, transmittance: np.ndarray, photon_number: np.ndarray, datetimes: np.ndarray, electronic_noise: np.ndarray, shot_noise: np.ndarray, source_script: str, command_line: str, attenuation_values: np.ndarray) -> None.
