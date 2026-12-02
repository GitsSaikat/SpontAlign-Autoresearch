# Documented scope

connect a QKD implementation to a valid security argument and identify missing obligations.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `tno_qkd_key_rate-0155` — bound_f(number_of_pulses: int, probability: float, epsilon: NDArray[np.float64]) -> NDArray[np.float64]; retained lines 2038–2050.
- `openqkdsecurity-0024` — 3.2.8 Math Solver Modules; retained lines 1419–1544.
- `openqkdsecurity-0023` — 3.2.7 Key Rate Modules; retained lines 1206–1418.
- `tno_qkd_key_rate-0159` — solve_finite_lp(target_vacuum: float, target_single: float, probabilities_intensity_j: NDArray[np.float64], mu: NDArray[np.float64], max_num_photons: int, number_of_pulses: int, observed_count: NDArray[np.float64], epsilon_mu_j: NDArray[np.float64], epsilon_num_photons_M: float, epsilon_num_photons_M_in_basis_B: NDArray[np.float64]) -> scipy.optimize.OptimizeResult; retained lines 2093–2123.
- `openqkdsecurity-0030` — OpenQKDSecurity Version 2.2; retained lines 3252–3284.
- `tno_qkd_key_rate-0020` — src/tno/quantum/communication/qkd_key_rate/classical/__init__.py; retained lines 462–480.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qosst-1301` — Secret key rate in CV-QKD.
