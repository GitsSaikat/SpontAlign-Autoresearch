# Documented scope

Compare circuit behavior across PennyLane, Aer, or an independent reference implementation.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pennylane-0010` — CODE EXAMPLE: Quantum teleportation with qml.measure and qml.cond; retained lines 216–252.
- `mitiq-0019` — Frontends and Backends — Mitiq 1.1.0 documentation; retained lines 9816–9907.
- `pennylane-0017` — CODE EXAMPLE: Declare a QNode with the torch interface; retained lines 378–391.
- `pennylane-0129` — CODE EXAMPLE: Parameter Broadcasting: Run QNode on Array of Parameters (Python REPL); retained lines 3319–3333.
- `pennylane-0038` — CODE EXAMPLE: QNode with BasicEntanglerLayers; retained lines 940–956.
- `qiskit_aer-0009` — Density Matrix and Matrix Product State Simulation; retained lines 172–190.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.
