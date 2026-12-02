# Documented scope

define a CV-QKD model with explicit normalization and trust conventions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qosst-1313` — GaussianTrustedHeterodyneAsymptotic._skr(Va: float, T: float, xi: float, eta: float, Vel: float, beta: float) -> float; retained lines 23129–23147.
- `openqkdsecurity-0028` — 4.2 Diagnosing Common Problems; retained lines 1794–3244.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qosst-1112` — ExcessNoiseResults.__init__(self, configuration: Configuration, num_rep: int, excess_noise_bob: np.ndarray, transmittance: np.ndarray, photon_number: np.ndarray, datetimes: np.ndarray, electronic_noise: np.ndarray, shot_noise: np.ndarray, source_script: str, command_line: str) -> None.
- `qosst-1114` — TransmittanceResults.__init__(self, configuration: Configuration, num_rep: int, excess_noise_bob: np.ndarray, transmittance: np.ndarray, photon_number: np.ndarray, datetimes: np.ndarray, electronic_noise: np.ndarray, shot_noise: np.ndarray, source_script: str, command_line: str, attenuation_values: np.ndarray) -> None.
