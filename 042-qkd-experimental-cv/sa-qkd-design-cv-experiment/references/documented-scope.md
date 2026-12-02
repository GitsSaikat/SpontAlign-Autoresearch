# Documented scope

translate a CV-QKD question into a calibrated, reproducible experimental plan.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qosst-0177` — Parameters in the configuration file; retained lines 4083–4106.
- `qosst-0915` — dsp_alice(config: Configuration) -> Tuple[np.ndarray, np.ndarray, np.ndarray]; retained lines 15586–15597.
- `sequence-0180` — Step 1: Create the Network Configuration File; retained lines 3191–3351.
- `sequence-0188` — Step 1: Generate the Two-Node Topology; retained lines 3632–3644.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `qosst-0469` — ChannelVOAConfiguration.from_dict(self, config: dict) -> None.
- `sequence-0808` — Topology._load(self, config_source: str | dict) -> dict.
- `qkdnetsim-0027` — `LIBOQS_CPP_VERSION` was not declared.
