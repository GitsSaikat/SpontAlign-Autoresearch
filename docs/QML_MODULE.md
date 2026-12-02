# SpontAlign-Autoresearch — quantum machine learning

35 scientific workflows in 7 categories. Start with `sa-qml-lead-discovery`. Select documented procedures, establish scientific assumptions, execute a tiny reference case, and continue toward the recorded research question.

# SpontAlign-Autoresearch task routing

Choose the smallest documented scientific task and resolve its public skill name through the catalog.

## Research design and scientific reasoning

| Skill | Scientific procedure |
|---|---|
| `sa-qml-lead-discovery` | Coordinate an autonomous, evidence-driven QML investigation from a broad question or existing results |
| `sa-qml-form-mechanistic-hypotheses` | Turn an observed QML effect or broad topic into falsifiable explanations and informative experiments |
| `sa-qml-lock-study-protocol` | Define a prospective, resource-aware protocol for a QML experiment or replication |
| `sa-qml-audit-theory-assumptions` | Check whether a theoretical QML claim applies to a concrete algorithm and experiment |
| `sa-qml-audit-source-environment` | Resolve documentation/version conflicts and prepare a reproducible QML execution environment |

## Quantum data, encoding, and measurement

| Skill | Scientific procedure |
|---|---|
| `sa-qml-prepare-classical-data` | Prepare leakage-safe classical data for a quantum/classical learning comparison |
| `sa-qml-generate-quantum-data` | Construct reproducible quantum-state, circuit, or process datasets with independently checkable labels |
| `sa-qml-design-data-encodings` | Select and test angle, amplitude, basis, IQP, or re-uploading feature encodings |
| `sa-qml-design-measurements` | Choose valid readouts and estimate measurement cost for a QML task |
| `sa-qml-quantify-shot-uncertainty` | Assess sampling error and allocate measurement repetitions in QML |

## Quantum models and learning systems

| Skill | Scientific procedure |
|---|---|
| `sa-qml-build-variational-models` | Implement a parameterized circuit classifier or regressor with a defensible baseline |
| `sa-qml-build-quantum-kernels` | Construct fidelity or projected quantum kernels and evaluate kernel learning |
| `sa-qml-build-hybrid-networks` | Connect a quantum circuit layer to a classical learning pipeline |
| `sa-qml-learn-quantum-systems` | Design learning tasks involving quantum-state properties, phases, dynamics, or processes |
| `sa-qml-build-quantum-generators` | Implement and evaluate a quantum Born machine or related generative model |

## Optimization, gradients, and trainability

| Skill | Scientific procedure |
|---|---|
| `sa-qml-verify-quantum-gradients` | Select and validate analytic, adjoint, backpropagation, parameter-shift, or stochastic gradients |
| `sa-qml-optimize-quantum-models` | Select and diagnose optimization of a quantum or hybrid objective |
| `sa-qml-diagnose-trainability` | Investigate vanishing gradients, barren-plateau hypotheses, and optimization failure |
| `sa-qml-study-expressivity` | Test which target functions or task structures a quantum model can represent and learn |
| `sa-qml-optimize-quantum-geometry` | Evaluate quantum natural-gradient or metric-aware optimization |

## Simulation, compilation, and execution

| Skill | Scientific procedure |
|---|---|
| `sa-qml-execute-pennylane` | Build and run verified PennyLane QNodes for a QML investigation |
| `sa-qml-execute-aer` | Simulate QML circuits with Qiskit Aer and inspect exact/noisy/shot execution |
| `sa-qml-verify-backend-parity` | Compare circuit behavior across PennyLane, Aer, or an independent reference implementation |
| `sa-qml-compile-profile-circuits` | Assess how decomposition, transpilation, batching, and approximation affect QML correctness and cost |
| `sa-qml-design-hardware-protocols` | prepare a processor-agnostic hardware experiment protocol using documented circuit and noise models |

## Noise characterization and error mitigation

| Skill | Scientific procedure |
|---|---|
| `sa-qml-characterize-noise` | Build and audit noise models relevant to a quantum-learning question |
| `sa-qml-build-mitiq-executors` | Connect circuit frameworks to Mitiq with correct result types and cost tracking |
| `sa-qml-evaluate-zne` | Apply and assess Mitiq zero-noise extrapolation under a fair measurement budget |
| `sa-qml-evaluate-pec` | Apply or assess Mitiq probabilistic error cancellation with explicit model and sampling overhead |
| `sa-qml-compare-mitigation-strategies` | Select and evaluate readout mitigation, CDR, twirling, or combined mitigation without selection leakage |

## Evaluation, reproducibility, and discovery

| Skill | Scientific procedure |
|---|---|
| `sa-qml-benchmark-classical-controls` | Determine whether a QML result survives strong classical and encoding-matched comparisons |
| `sa-qml-design-causal-ablations` | Test explanations of QML behavior with controlled component changes |
| `sa-qml-confirm-qml-findings` | Validate exploratory QML findings on fresh conditions with uncertainty and failure reporting |
| `sa-qml-audit-quantum-advantage` | Evaluate whether a QML advantage claim is justified by its access model and evidence |
| `sa-qml-synthesize-next-discovery` | Turn a sequence of QML results into explanatory findings and the next informative investigation |

## Scientific execution

Read [QML scientific contract](QML_SCIENTIFIC_CONTRACT.md). Use the bundled source definitions and operations, keep evidence linked to the actual run, and preserve study inputs and proof hypotheses.
