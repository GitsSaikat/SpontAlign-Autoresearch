# Documented scope

reproduce a QKD study and localize disagreements without hiding changed assumptions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qkdnetsim-0021` — 5. Apply QKDNetSim patches; retained lines 576–584.
- `tno_qkd_key_rate-0163` — BB84FullyAsymptoticKeyRateEstimate.optimize_rate(self, *, attenuation: float, x0: ArrayLike | None=None, bounds: list[tuple[float, float]] | None=None) -> tuple[dict[str, NDArray[np.float64]], float]; retained lines 2156–2172.
- `openqkdsecurity-0010` — 2.2.1 MainIteration; retained lines 338–358.
- `qkdnetsim-0019` — 3. Download QKDNetSim; retained lines 555–564.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qosst-0879` — Using qosst-alice.
- `qosst-0995` — qosst-bob-tools.
- `qosst-1032` — Using qosst-bob.
