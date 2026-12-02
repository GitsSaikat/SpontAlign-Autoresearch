# Documented scope

check parameter derivatives before using them for hardware optimization or inference.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `meep-0277` — Derivatives with Respect to Shape Parameters; retained lines 5096–5480.
- `meep-0278` — Shape Optimization of a Multilayer Stack; retained lines 5481–5925.
- `qtcad-0634` — 1.5. Computing the derivative of the confinement potential with respect to the barrier gate voltage; retained lines 36251–36296.
- `sqcircuit-0006` — Circuit; retained lines 95–497.
- `qutip-0456` — qutip-qoc: Quantum Optimal Control; retained lines 28207–28224.
- `qtcad-0688` — 3.5. Solving Poisson’s equation and analyzing the results; retained lines 38891–39001.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `palace-0198` — [Perfect magnetic conductor (PMC) boundary](#Perfect-magnetic-conductor-(PMC)-boundary).
