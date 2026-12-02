# Documented scope

test a selected design or mechanism with frozen choices and fresh evidence.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `qtcad-1307` — 4.3.3. Simulation parameters; retained lines 73103–73148.
- `qtcad-1014` — 4.6. NEGF-specific simulation parameters; retained lines 55527–55622.
- `palace-0178` — [Tuning parameters](#Tuning-parameters); retained lines 5208–5218.
- `kqcircuits-0382` — kqcircuits.simulations.export.elmer.elmer\_solution; retained lines 16449–16720.
- `meep-0374` — Simulation; retained lines 15383–15656.
- `kqcircuits-0377` — kqcircuits.simulations.export.ansys.ansys\_solution; retained lines 15950–16168.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `meep-0502` — Improving Temporal Convergence.
