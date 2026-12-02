# Documented scope

search intensities, basis probabilities, block sizes, or modulation under fixed scientific constraints.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tno_qkd_key_rate-0159` — solve_finite_lp(target_vacuum: float, target_single: float, probabilities_intensity_j: NDArray[np.float64], mu: NDArray[np.float64], max_num_photons: int, number_of_pulses: int, observed_count: NDArray[np.float64], epsilon_mu_j: NDArray[np.float64], epsilon_num_photons_M: float, epsilon_num_photons_M_in_basis_B: NDArray[np.float64]) -> scipy.optimize.OptimizeResult; retained lines 2093–2123.
- `tno_qkd_key_rate-0163` — BB84FullyAsymptoticKeyRateEstimate.optimize_rate(self, *, attenuation: float, x0: ArrayLike | None=None, bounds: list[tuple[float, float]] | None=None) -> tuple[dict[str, NDArray[np.float64]], float]; retained lines 2156–2172.
- `tno_qkd_key_rate-0187` — BBM92AsymptoticKeyRateEstimate.optimize_rate(self, *, attenuation: float, x0: ArrayLike | None=None, bounds: list[tuple[float, float]] | None=None) -> tuple[dict[str, NDArray[np.float64]], float]; retained lines 2650–2666.
- `qosst-0559` — class PCSQAMModulation; retained lines 9109–9116.
- `openqkdsecurity-0025` — 3.2.9 Optimizer Modules; retained lines 1545–1609.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qosst-0546` — GaussianModulation.__init__(self, variance: float, **_kwargs) -> None.
- `qosst-1417` — GaussianModulationAsymptoticCalculator.snr(self) -> float.
