# Documented scope

define adversary capabilities and trusted components for a QKD investigation.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `openqkdsecurity-0021` — 3.2.5 Description Modules; retained lines 1131–1175.
- `openqkdsecurity-0030` — OpenQKDSecurity Version 2.2; retained lines 3252–3284.
- `qosst-0468` — class ChannelVOAConfiguration; retained lines 8116–8122.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `openqkdsecurity-0022` — 3.2.6 Channel Modules.
- `qosst-0684` — FakeADC.__init__(self, _dev_id: Any, channels: List[Any], *_args, **_kwargs) -> None.
- `qosst-0695` — LoadingADC.__init__(self, _dev_id: Any, channels: List[Any], *_args, **_kwargs) -> None.
- `sequence-0698` — Function Descriptions.
