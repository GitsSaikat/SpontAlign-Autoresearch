# Documented scope

cross-check device calculations with analytic limits and independent tiny models.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qutip-0035` — Stochastic Schrödinger Equation and Master Equation; retained lines 11851–12962.
- `scqubits-0254` — Transmon; retained lines 20873–20904.
- `qtcad-0676` — 4.5. Solving the Poisson and Schrödinger equations; retained lines 38369–38513.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `pyepr-0201` — Part 4 — Convergence comparison: transmon vs. fluxonium.
- `scqubits-0051` — Example 2: two transmons coupled to a resonator.
- `pyepr-0106` — [Convergence plot raises `ValueError: Data has no positive values`](#id19).
- `meep-0502` — Improving Temporal Convergence.
