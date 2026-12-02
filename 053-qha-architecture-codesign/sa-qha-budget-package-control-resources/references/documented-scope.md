# Documented scope

connect device architecture to physical packaging, wiring, thermal and control constraints.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `gdsfactory-1816` — Add ports from pins; retained lines 41561–41953.
- `pyepr-0210` — 2 — Transmon coupled to a readout resonator; retained lines 11605–11662.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `meep-0023` — Linux and BSD Binary Packages.
- `qtcad-0581` — Device package (superconducting circuits).
- `gdsfactory-1670` — Instances and ports.
- `pyepr-0159` — Introduction: The Key Players in Superconducting Qubit Design.
- `palace-0161` — [Controlling inactive ports](#Controlling-inactive-ports).
