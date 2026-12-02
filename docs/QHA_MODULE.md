# SpontAlign-Autoresearch — quantum hardware architectures

46 scientific workflows in 10 categories. Start with `sa-qha-lead-discovery`. Select documented procedures, establish scientific assumptions, execute a tiny reference case, and continue toward the recorded research question.

# SpontAlign-Autoresearch task routing

Choose the smallest documented scientific task and resolve its public skill name through the catalog.

## Research questions, hypotheses, and study design

| Skill | Scientific procedure |
|---|---|
| `sa-qha-lead-discovery` | carry a broad quantum-hardware question through a bounded scientific cycle |
| `sa-qha-form-mechanistic-hypotheses` | turn a device observation into testable physical and numerical explanations |
| `sa-qha-lock-design-study` | prespecify a fair simulation or hardware-design comparison and its claim gate |
| `sa-qha-map-platform-evidence` | identify hardware research gaps under comparable physical and fabrication assumptions |
| `sa-qha-audit-tools-conventions` | resolve solver capabilities, source coverage, APIs, units, and data contracts before execution |

## Superconducting circuits and Hamiltonian design

| Skill | Scientific procedure |
|---|---|
| `sa-qha-quantize-superconducting-circuits` | construct and validate a Hamiltonian from a superconducting circuit topology |
| `sa-qha-infer-circuit-spectra` | fit superconducting circuit parameters while testing identifiability and model adequacy |
| `sa-qha-engineer-couplers-modes` | study superconducting coupling, avoided crossings, and interaction mechanisms |
| `sa-qha-analyze-loss-noise` | connect microscopic or phenomenological noise models to coherence and device tradeoffs |
| `sa-qha-search-circuit-topologies` | explore circuit topologies under physical, numerical, and fabrication constraints |

## Electromagnetics, quantization, and package modes

| Skill | Scientific procedure |
|---|---|
| `sa-qha-simulate-electromagnetic-devices` | build and audit electromagnetic calculations for quantum-device observables |
| `sa-qha-establish-solver-convergence` | separate discretization and truncation artifacts from physical hardware effects |
| `sa-qha-audit-boundaries-materials` | test whether electromagnetic boundary and material choices preserve the intended device physics |
| `sa-qha-extract-quantum-hamiltonians` | convert electromagnetic modes into a validated superconducting Hamiltonian |
| `sa-qha-diagnose-package-crosstalk` | identify geometry and packaging mechanisms that create unwanted hardware interactions |

## Layout, connectivity, and fabrication interfaces

| Skill | Scientific procedure |
|---|---|
| `sa-qha-create-parametric-layouts` | translate a device hypothesis into reproducible parameterized layout geometry |
| `sa-qha-audit-connectivity-design-rules` | check physical layout intent against ports, nets, geometry, and process constraints |
| `sa-qha-model-process-variation` | predict process-sensitive device behavior and distinguish robustness from nominal optimization |
| `sa-qha-prepare-fabrication-handoff` | produce a reviewable fabrication or solver handoff with preserved provenance and assumptions |

## Photonic devices and quantum-optical interfaces

| Skill | Scientific procedure |
|---|---|
| `sa-qha-simulate-passive-photonics` | model waveguides, cavities, and couplers with physically validated field calculations |
| `sa-qha-design-photonic-circuits` | compose photonic components into layout and circuit models with consistent interfaces |
| `sa-qha-optimize-photonic-structures` | search photonic geometries while testing gradient correctness, fabrication limits, and numerical artifacts |
| `sa-qha-model-quantum-optical-interfaces` | connect optical components to emitter, detector, and quantum-state dynamics |
| `sa-qha-audit-photonic-metrics` | verify optical and quantum performance claims with consistent normalization and conditioning |

## Semiconductor devices and spin architectures

| Skill | Scientific procedure |
|---|---|
| `sa-qha-solve-semiconductor-confinement` | model electrostatics and quantum confinement with validated device assumptions |
| `sa-qha-analyze-charge-transport` | study charge stability, tunneling, and many-body effects with a justified transport model |
| `sa-qha-model-spin-valley-structure` | evaluate spin-qubit properties with explicit multiscale and disorder assumptions |
| `sa-qha-map-spin-control-models` | derive a validated spin-control Hamiltonian from device-level predictions |

## Dynamics, control, leakage, and readout

| Skill | Scientific procedure |
|---|---|
| `sa-qha-construct-open-system-models` | build traceable quantum dynamics models for device-level investigations |
| `sa-qha-evaluate-pulses-leakage` | assess hardware control beyond an ideal two-level target |
| `sa-qha-model-readout-measurement` | connect resonator or device dynamics to readout observables and backaction |
| `sa-qha-validate-model-reductions` | check effective Hamiltonian, mode truncation and surrogate reductions against retained physics |

## Optimization, sensitivity, inference, and yield

| Skill | Scientific procedure |
|---|---|
| `sa-qha-optimize-hardware-tradeoffs` | search device parameters under physical constraints and competing scientific objectives |
| `sa-qha-validate-hardware-gradients` | check parameter derivatives before using them for hardware optimization or inference |
| `sa-qha-estimate-robust-yield` | quantify design robustness or yield under justified process and operating uncertainty |
| `sa-qha-infer-calibrated-device-models` | fit device parameters while accounting for uncertainty and model discrepancy |
| `sa-qha-design-multifidelity-studies` | combine analytic, reduced, field and experimental models without hiding their discrepancies |

## Architecture tradeoffs and system co-design

| Skill | Scientific procedure |
|---|---|
| `sa-qha-compare-hardware-architectures` | evaluate architecture choices under matched physical tasks and resource constraints |
| `sa-qha-codesign-connectivity-spectra` | study interaction graphs, frequency allocation and collision/leakage tradeoffs |
| `sa-qha-budget-package-control-resources` | connect device architecture to physical packaging, wiring, thermal and control constraints |
| `sa-qha-map-device-errors-to-systems` | translate device evidence into justified noise and resource inputs for architecture or QEC analysis |

## Validation, explanation, and discovery synthesis

| Skill | Scientific procedure |
|---|---|
| `sa-qha-verify-independent-hardware-references` | cross-check device calculations with analytic limits and independent tiny models |
| `sa-qha-design-hardware-ablations` | test why a hardware design or control change improves a scientific outcome |
| `sa-qha-reproduce-hardware-studies` | reproduce device or architecture results with traceable model and fabrication assumptions |
| `sa-qha-confirm-hardware-findings` | test a selected design or mechanism with frozen choices and fresh evidence |
| `sa-qha-synthesize-hardware-discovery` | build explanatory understanding and select the next informative hardware investigation |

## Scientific execution

Read [QHA scientific contract](QHA_SCIENTIFIC_CONTRACT.md). Use the bundled source definitions and operations, keep evidence linked to the actual run, and preserve study inputs and proof hypotheses.
