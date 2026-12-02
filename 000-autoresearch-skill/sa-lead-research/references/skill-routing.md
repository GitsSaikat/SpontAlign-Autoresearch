# Skill routing

Resolve names through the local catalog or the agent's installed skill inventory. Do not assume directory names from a framework label. Skills are loaded on demand.

| Category | Skill names |
|---|---|
| 000-autoresearch-skill | `sa-lead-research`; `sa-design-study-protocols`; `sa-resume-bounded-research` |
| 001-model-architecture | `sa-train-litgpt`; `sa-build-mamba`; `sa-experiment-nanogpt`; `sa-build-rwkv`; `sa-pretrain-torchtitan`; `sa-specify-model-interfaces`; `sa-compare-model-architectures` |
| 002-tokenization | `sa-train-hf-tokenizer`; `sa-train-sentencepiece`; `sa-audit-tokenization`; `sa-migrate-tokenizer-model` |
| 003-fine-tuning | `sa-finetune-axolotl`; `sa-finetune-llamafactory`; `sa-adapt-model-peft`; `sa-finetune-unsloth`; `sa-audit-tuning-data`; `sa-evaluate-tuning-regressions` |
| 004-mechanistic-interpretability | `sa-trace-model-nnsight`; `sa-intervene-pyvene`; `sa-analyze-sparse-features`; `sa-inspect-transformerlens`; `sa-design-intervention-controls`; `sa-validate-feature-interpretations` |
| 005-data-processing | `sa-curate-nemo`; `sa-process-ray-data`; `sa-validate-data-contracts`; `sa-audit-splits-leakage` |
| 006-post-training | `sa-train-grpo`; `sa-train-miles`; `sa-train-openrlhf`; `sa-train-simpo`; `sa-train-slime`; `sa-train-torchforge`; `sa-train-trl`; `sa-train-verl`; `sa-audit-reward-functions`; `sa-validate-rollout-consistency` |
| 007-safety-alignment | `sa-design-constitutional-feedback`; `sa-evaluate-llamaguard`; `sa-configure-nemo-rails`; `sa-detect-prompt-injection`; `sa-review-research-data-ethics`; `sa-red-team-research-tools` |
| 008-distributed-training | `sa-distribute-accelerate`; `sa-scale-deepspeed`; `sa-scale-megatron`; `sa-shard-pytorch-fsdp2`; `sa-train-lightning`; `sa-lead-ray-train`; `sa-verify-distributed-equivalence`; `sa-test-checkpoint-recovery` |
| 009-infrastructure | `sa-provision-lambda`; `sa-execute-modal`; `sa-schedule-skypilot`; `sa-plan-compute-budgets`; `sa-package-research-environments` |
| 010-optimization | `sa-quantize-awq`; `sa-quantize-bitsandbytes`; `sa-optimize-attention`; `sa-convert-gguf`; `sa-quantize-gptq`; `sa-quantize-hqq`; `sa-diagnose-training`; `sa-profile-research-workloads`; `sa-plan-efficient-search` |
| 011-evaluation | `sa-evaluate-code-models`; `sa-evaluate-lm-harness`; `sa-evaluate-nemo`; `sa-design-evaluation-protocols`; `sa-assess-uncertainty-robustness` |
| 012-inference-serving | `sa-serve-llamacpp`; `sa-serve-sglang`; `sa-serve-tensorrt`; `sa-serve-vllm`; `sa-benchmark-inference`; `sa-validate-inference-contracts` |
| 013-mlops | `sa-track-mlflow`; `sa-track-swanlab`; `sa-inspect-tensorboard`; `sa-track-wandb`; `sa-version-research-artifacts`; `sa-export-portable-results` |
| 014-agents | `sa-evolve-agent-policies`; `sa-build-autogpt-workflows`; `sa-coordinate-crewai`; `sa-build-langchain-agents`; `sa-build-llamaindex-research`; `sa-specify-tool-contracts`; `sa-evaluate-research-agents` |
| 015-rag | `sa-index-chroma`; `sa-index-faiss`; `sa-index-pinecone`; `sa-index-qdrant`; `sa-embed-sentence-transformers`; `sa-build-hybrid-retrieval`; `sa-verify-retrieved-evidence` |
| 016-prompt-engineering | `sa-optimize-dspy`; `sa-constrain-guidance`; `sa-extract-instructor`; `sa-constrain-outlines`; `sa-version-research-prompts`; `sa-validate-structured-extractions` |
| 017-observability | `sa-trace-langsmith`; `sa-trace-phoenix`; `sa-trace-evidence-lineage`; `sa-monitor-research-jobs` |
| 018-multimodal | `sa-generate-audiocraft`; `sa-analyze-blip2`; `sa-compare-clip`; `sa-evaluate-cosmos`; `sa-evaluate-llava`; `sa-adapt-openpi`; `sa-adapt-openvla-oft`; `sa-segment-sam`; `sa-generate-diffusion-assets`; `sa-transcribe-whisper`; `sa-validate-multimodal-alignment`; `sa-audit-synthetic-data` |
| 019-emerging-techniques | `sa-distill-models`; `sa-extend-context`; `sa-merge-models`; `sa-prune-models`; `sa-train-mixture-experts`; `sa-evaluate-speculative-decoding`; `sa-assess-method-transfer`; `sa-evaluate-method-compositions` |
| 020-ml-paper-writing | `sa-plot-research-evidence`; `sa-write-evidence-manuscripts`; `sa-present-research`; `sa-write-systems-manuscripts`; `sa-verify-research-citations`; `sa-prepare-research-submissions` |
| 021-research-ideation | `sa-form-research-hypotheses`; `sa-reframe-research-problems`; `sa-map-research-literature`; `sa-prioritize-informative-studies` |
| 022-agent-native-research-artifact | `sa-compile-research-artifacts`; `sa-record-research-provenance`; `sa-review-research-rigor`; `sa-maintain-claim-evidence-links`; `sa-assess-evidence-change-impact` |

## Quantum machine learning extension

For a broad QML question route to `sa-qml-lead-discovery`. For direct tasks use the category/name map below; all names resolve through the catalog.

| Category | Skills |
|---|---|
| Research design and scientific reasoning | `sa-qml-lead-discovery`, `sa-qml-form-mechanistic-hypotheses`, `sa-qml-lock-study-protocol`, `sa-qml-audit-theory-assumptions`, `sa-qml-audit-source-environment` |
| Quantum data, encoding, and measurement | `sa-qml-prepare-classical-data`, `sa-qml-generate-quantum-data`, `sa-qml-design-data-encodings`, `sa-qml-design-measurements`, `sa-qml-quantify-shot-uncertainty` |
| Quantum models and learning systems | `sa-qml-build-variational-models`, `sa-qml-build-quantum-kernels`, `sa-qml-build-hybrid-networks`, `sa-qml-learn-quantum-systems`, `sa-qml-build-quantum-generators` |
| Optimization, gradients, and trainability | `sa-qml-verify-quantum-gradients`, `sa-qml-optimize-quantum-models`, `sa-qml-diagnose-trainability`, `sa-qml-study-expressivity`, `sa-qml-optimize-quantum-geometry` |
| Simulation, compilation, and execution | `sa-qml-execute-pennylane`, `sa-qml-execute-aer`, `sa-qml-verify-backend-parity`, `sa-qml-compile-profile-circuits`, `sa-qml-design-hardware-protocols` |
| Noise characterization and error mitigation | `sa-qml-characterize-noise`, `sa-qml-build-mitiq-executors`, `sa-qml-evaluate-zne`, `sa-qml-evaluate-pec`, `sa-qml-compare-mitigation-strategies` |
| Evaluation, reproducibility, and discovery | `sa-qml-benchmark-classical-controls`, `sa-qml-design-causal-ablations`, `sa-qml-confirm-qml-findings`, `sa-qml-audit-quantum-advantage`, `sa-qml-synthesize-next-discovery` |

## Quantum error correction extension

For a broad QEC question route to `sa-qec-lead-discovery`. Use specific scientific tasks below when the scope is already clear.

| Category | Skills |
|---|---|
| Research questions, hypotheses, and study design | `sa-qec-lead-discovery`, `sa-qec-form-mechanistic-hypotheses`, `sa-qec-lock-study-protocol`, `sa-qec-map-literature-assumptions`, `sa-qec-audit-source-environment` |
| Code construction, algebra, and logical structure | `sa-qec-validate-stabilizer-algebra`, `sa-qec-construct-css-ldpc`, `sa-qec-build-topological-experiments`, `sa-qec-analyze-distance-logicals`, `sa-qec-search-code-structures` |
| Noise, syndrome extraction, and fault tolerance | `sa-qec-specify-noise-access`, `sa-qec-design-syndrome-extraction`, `sa-qec-audit-detector-error-models`, `sa-qec-analyze-fault-propagation`, `sa-qec-study-correlations-drift` |
| Decoder design, diagnosis, and learning | `sa-qec-decode-matching`, `sa-qec-decode-bp-osd`, `sa-qec-decode-bp-lsd`, `sa-qec-learn-decoders`, `sa-qec-design-streaming-decoders`, `sa-qec-diagnose-degeneracy` |
| Simulation, sampling, and experiment execution | `sa-qec-execute-stim`, `sa-qec-run-sinter-studies`, `sa-qec-verify-reference-parity`, `sa-qec-estimate-rare-failures` |
| Thresholds, scaling, and resource tradeoffs | `sa-qec-estimate-thresholds`, `sa-qec-analyze-finite-size-scaling`, `sa-qec-measure-decoder-resources`, `sa-qec-analyze-below-threshold-cost` |
| Validation, explanation, and discovery synthesis | `sa-qec-design-causal-ablations`, `sa-qec-confirm-findings`, `sa-qec-reproduce-qec-results`, `sa-qec-audit-proofs-claims`, `sa-qec-synthesize-next-discovery` |

## Quantum key distribution extension

For broad QKD research route to `sa-qkd-lead-discovery`; select specific tasks as appropriate.

| Category | Skills |
|---|---|
| Research questions, hypotheses, and protocols | `sa-qkd-lead-discovery`, `sa-qkd-form-discriminating-hypotheses`, `sa-qkd-lock-study-protocol`, `sa-qkd-audit-source-environment`, `sa-qkd-map-literature-claims` |
| Protocol families, channels, and device assumptions | `sa-qkd-specify-security-model`, `sa-qkd-model-dv-decoy-protocols`, `sa-qkd-model-cv-protocols`, `sa-qkd-audit-device-imperfections`, `sa-qkd-compare-protocol-trust` |
| Security proofs and numerical certification | `sa-qkd-construct-security-proof`, `sa-qkd-run-numerical-security`, `sa-qkd-validate-quantum-constraints`, `sa-qkd-audit-composable-budget`, `sa-qkd-bound-security-approximations` |
| Parameter estimation and finite-key inference | `sa-qkd-design-parameter-estimation`, `sa-qkd-estimate-finite-secret-length`, `sa-qkd-infer-decoy-yields`, `sa-qkd-optimize-qkd-parameters`, `sa-qkd-analyze-drift-selection` |
| Reconciliation, privacy amplification, and authentication | `sa-qkd-audit-sifting-transcripts`, `sa-qkd-evaluate-reconciliation`, `sa-qkd-verify-key-correctness`, `sa-qkd-design-privacy-amplification`, `sa-qkd-account-authentication-keys` |
| CV-QKD experiments, calibration, and signal processing | `sa-qkd-design-cv-experiment`, `sa-qkd-calibrate-shot-noise`, `sa-qkd-validate-cv-dsp`, `sa-qkd-validate-cv-key-estimation` |
| Network simulation, key management, and resources | `sa-qkd-simulate-physical-networks`, `sa-qkd-simulate-qkd-services`, `sa-qkd-model-key-routing`, `sa-qkd-measure-qkd-resources` |
| Validation, explanation, and discovery synthesis | `sa-qkd-verify-independent-references`, `sa-qkd-design-causal-ablations`, `sa-qkd-confirm-qkd-findings`, `sa-qkd-reproduce-qkd-results`, `sa-qkd-synthesize-qkd-discovery` |

## Quantum hardware architectures extension

For broad hardware research use `sa-qha-lead-discovery`; route to the smallest scientific task.

| Category | Public skills |
|---|---|
| Research questions, hypotheses, and study design | `sa-qha-lead-discovery`, `sa-qha-form-mechanistic-hypotheses`, `sa-qha-lock-design-study`, `sa-qha-map-platform-evidence`, `sa-qha-audit-tools-conventions` |
| Superconducting circuits and Hamiltonian design | `sa-qha-quantize-superconducting-circuits`, `sa-qha-infer-circuit-spectra`, `sa-qha-engineer-couplers-modes`, `sa-qha-analyze-loss-noise`, `sa-qha-search-circuit-topologies` |
| Electromagnetics, quantization, and package modes | `sa-qha-simulate-electromagnetic-devices`, `sa-qha-establish-solver-convergence`, `sa-qha-audit-boundaries-materials`, `sa-qha-extract-quantum-hamiltonians`, `sa-qha-diagnose-package-crosstalk` |
| Layout, connectivity, and fabrication interfaces | `sa-qha-create-parametric-layouts`, `sa-qha-audit-connectivity-design-rules`, `sa-qha-model-process-variation`, `sa-qha-prepare-fabrication-handoff` |
| Photonic devices and quantum-optical interfaces | `sa-qha-simulate-passive-photonics`, `sa-qha-design-photonic-circuits`, `sa-qha-optimize-photonic-structures`, `sa-qha-model-quantum-optical-interfaces`, `sa-qha-audit-photonic-metrics` |
| Semiconductor devices and spin architectures | `sa-qha-solve-semiconductor-confinement`, `sa-qha-analyze-charge-transport`, `sa-qha-model-spin-valley-structure`, `sa-qha-map-spin-control-models` |
| Dynamics, control, leakage, and readout | `sa-qha-construct-open-system-models`, `sa-qha-evaluate-pulses-leakage`, `sa-qha-model-readout-measurement`, `sa-qha-validate-model-reductions` |
| Optimization, sensitivity, inference, and yield | `sa-qha-optimize-hardware-tradeoffs`, `sa-qha-validate-hardware-gradients`, `sa-qha-estimate-robust-yield`, `sa-qha-infer-calibrated-device-models`, `sa-qha-design-multifidelity-studies` |
| Architecture tradeoffs and system co-design | `sa-qha-compare-hardware-architectures`, `sa-qha-codesign-connectivity-spectra`, `sa-qha-budget-package-control-resources`, `sa-qha-map-device-errors-to-systems` |
| Validation, explanation, and discovery synthesis | `sa-qha-verify-independent-hardware-references`, `sa-qha-design-hardware-ablations`, `sa-qha-reproduce-hardware-studies`, `sa-qha-confirm-hardware-findings`, `sa-qha-synthesize-hardware-discovery` |

## Computational complexity extension

For broad complexity research use `sa-cc-lead-discovery`; route to the smallest scientific task.

| Category | Public skills |
|---|---|
| Questions, conjectures, and research design | `sa-cc-lead-discovery`, `sa-cc-form-falsifiable-conjectures`, `sa-cc-audit-theorem-literature`, `sa-cc-lock-research-protocol`, `sa-cc-prioritize-proof-obligations` |
| Representations, computation models, and costs | `sa-cc-specify-computation-model`, `sa-cc-audit-encoding-size`, `sa-cc-define-resource-semantics`, `sa-cc-formalize-asymptotic-statements`, `sa-cc-transfer-model-bounds` |
| Algorithmic upper bounds and amortized analysis | `sa-cc-derive-loop-bounds`, `sa-cc-solve-cost-recurrences`, `sa-cc-design-amortized-potentials`, `sa-cc-analyze-space-bit-costs`, `sa-cc-refine-verified-algorithms` |
| Reductions, completeness, and lower bounds | `sa-cc-construct-efficient-reductions`, `sa-cc-prove-membership-completeness`, `sa-cc-derive-lower-bound-families`, `sa-cc-audit-conditional-hardness`, `sa-cc-compose-reduction-chains` |
| Parameterized, randomized, and specialized complexity | `sa-cc-analyze-parameterized-complexity`, `sa-cc-analyze-randomized-costs`, `sa-cc-analyze-approximation-costs`, `sa-cc-analyze-parallel-oracle-costs`, `sa-cc-map-specialized-complexity` |
| Formalization, proof checking, and trusted assumptions | `sa-cc-select-proof-environment`, `sa-cc-prove-lean-cost-bounds`, `sa-cc-prove-coq-complexity-theorems`, `sa-cc-prove-isabelle-resource-bounds`, `sa-cc-audit-proof-trust` |
| Program abstraction and automated resource analysis | `sa-cc-abstract-integer-programs`, `sa-cc-run-koat-analysis`, `sa-cc-run-aprove-analysis`, `sa-cc-diagnose-analysis-failures`, `sa-cc-crosscheck-analysis-results` |
| Counterexamples, empirical evidence, and discovery | `sa-cc-search-counterexample-families`, `sa-cc-design-scaling-experiments`, `sa-cc-reproduce-complexity-results`, `sa-cc-confirm-complexity-findings`, `sa-cc-synthesize-next-discovery` |

## ML/AI theory extension

For broad theoretical ML research use `sa-mlt-lead-discovery`; route to the smallest scientific task.

| Category | Public skills |
|---|---|
| Research questions, conjectures, and scientific strategy | `sa-mlt-lead-discovery`, `sa-mlt-form-theory-conjectures`, `sa-mlt-audit-theory-literature`, `sa-mlt-lock-theory-study`, `sa-mlt-prioritize-theory-obligations` |
| Mathematical models, assumptions, and semantics | `sa-mlt-specify-learning-model`, `sa-mlt-separate-learning-errors`, `sa-mlt-audit-analytic-assumptions`, `sa-mlt-specify-probability-contract`, `sa-mlt-model-linear-operators` |
| Statistical learning and generalization | `sa-mlt-derive-moment-tail-bounds`, `sa-mlt-prove-uniform-generalization`, `sa-mlt-analyze-stability-generalization`, `sa-mlt-evaluate-finite-posterior-risk`, `sa-mlt-derive-statistical-lower-bounds` |
| Optimization rates and algorithm mechanisms | `sa-mlt-derive-descent-inequalities`, `sa-mlt-design-convergence-potentials`, `sa-mlt-prove-optimization-rates`, `sa-mlt-analyze-proximal-splitting`, `sa-mlt-explain-optimizer-improvements` |
| Stochastic processes and reinforcement-learning theory | `sa-mlt-analyze-stochastic-gradients`, `sa-mlt-prove-martingale-learning-lemmas`, `sa-mlt-analyze-stochastic-approximation`, `sa-mlt-analyze-markov-dependent-learning`, `sa-mlt-prove-rl-fixed-point-results` |
| Representation, approximation, and information | `sa-mlt-analyze-network-approximation`, `sa-mlt-analyze-finite-feature-spaces`, `sa-mlt-analyze-identifiability-symmetries`, `sa-mlt-study-implicit-bias`, `sa-mlt-analyze-finite-probability-models` |
| Conjecture exploration and counterexample search | `sa-mlt-search-structured-counterexamples`, `sa-mlt-use-smt-for-conjectures`, `sa-mlt-discover-equational-lemmas`, `sa-mlt-generalize-proof-patterns`, `sa-mlt-test-assumption-necessity` |
| Formal proof construction and search | `sa-mlt-pin-compatible-proof-tools`, `sa-mlt-decompose-formal-theorems`, `sa-mlt-retrieve-and-align-lemmas`, `sa-mlt-search-lean-proofs`, `sa-mlt-trace-proof-dependencies` |
| Symbolic and numerical theory assistance | `sa-mlt-derive-symbolic-theory-identities`, `sa-mlt-explore-performance-estimation`, `sa-mlt-reconstruct-optimization-certificates`, `sa-mlt-bound-functions-with-enclosures`, `sa-mlt-validate-differentiable-specifications` |
| Proof audit, reproducibility, and discovery synthesis | `sa-mlt-audit-theorem-trust`, `sa-mlt-reproduce-theory-results`, `sa-mlt-design-theory-experiments`, `sa-mlt-confirm-theory-discoveries`, `sa-mlt-synthesize-theory-discoveries` |

## Research data engineering extension

For broad research data engineering use `sa-de-lead-discovery`; route to the smallest scientific task.

| Category | Public skills |
|---|---|
| Research questions, data strategy, and study design | `sa-de-lead-discovery`, `sa-de-form-data-hypotheses`, `sa-de-specify-data-contracts`, `sa-de-audit-source-coverage`, `sa-de-lock-data-study`, `sa-de-select-minimal-data-stack` |
| Source acquisition and incremental ingestion | `sa-de-profile-source-interfaces`, `sa-de-ingest-paginated-apis`, `sa-de-design-incremental-loads`, `sa-de-extract-consistent-databases`, `sa-de-ingest-files-and-objects`, `sa-de-reconcile-source-changes` |
| Schemas, identity, time, and data semantics | `sa-de-design-identity-and-grain`, `sa-de-validate-types-and-nulls`, `sa-de-normalize-time-semantics`, `sa-de-harmonize-units-and-categories`, `sa-de-manage-schema-evolution`, `sa-de-prevent-research-data-leakage` |
| Transformations, SQL, and analytical models | `sa-de-build-dataframe-transformations`, `sa-de-audit-join-cardinality`, `sa-de-design-sql-analytical-models`, `sa-de-validate-sql-dialect-transfers`, `sa-de-build-incremental-models`, `sa-de-validate-aggregations-and-windows` |
| Storage, table evolution, and reproducible snapshots | `sa-de-design-columnar-layouts`, `sa-de-freeze-research-snapshots`, `sa-de-manage-iceberg-tables`, `sa-de-manage-delta-tables`, `sa-de-publish-datasets-atomically`, `sa-de-study-retention-and-replay` |
| Orchestration, backfills, and failure recovery | `sa-de-design-recoverable-workflows`, `sa-de-make-tasks-replay-safe`, `sa-de-plan-partitions-and-backfills`, `sa-de-manage-pipeline-state`, `sa-de-coordinate-transactions-and-concurrency`, `sa-de-recover-failed-data-runs` |
| Distributed execution and performance studies | `sa-de-choose-execution-strategy`, `sa-de-analyze-query-plans`, `sa-de-control-partitions-and-skew`, `sa-de-control-memory-and-spill`, `sa-de-benchmark-data-systems`, `sa-de-study-data-system-scalability` |
| Streaming, event time, and delivery semantics | `sa-de-specify-event-streams`, `sa-de-design-event-time-windows`, `sa-de-manage-kafka-offsets`, `sa-de-design-stateful-streaming`, `sa-de-verify-delivery-semantics`, `sa-de-reconcile-batch-and-stream` |
| Data quality, lineage, and evidence integrity | `sa-de-design-data-quality-checks`, `sa-de-audit-missingness-and-selection`, `sa-de-detect-data-contract-drift`, `sa-de-record-research-lineage`, `sa-de-audit-dataset-provenance`, `sa-de-validate-privacy-and-access-boundaries` |
| Independent validation and discovery synthesis | `sa-de-verify-independent-data-references`, `sa-de-run-metamorphic-data-tests`, `sa-de-inject-data-pipeline-failures`, `sa-de-reproduce-data-studies`, `sa-de-confirm-data-discoveries`, `sa-de-synthesize-data-discoveries` |

## AI for Social Science extension

Start with `sa-ss-lead-discovery` for a broad social research question.

| Category | Public skills |
|---|---|
| Scientific questions, mechanisms, and discovery | `sa-ss-lead-discovery`, `sa-ss-form-social-mechanisms`, `sa-ss-map-constructs-and-estimands`, `sa-ss-diagnose-research-designs`, `sa-ss-lock-social-study`, `sa-ss-audit-social-evidence` |
| Questionnaires, interview instruments, and pretesting | `sa-ss-design-survey-questionnaires`, `sa-ss-design-interview-guides`, `sa-ss-construct-response-scales`, `sa-ss-pretest-question-comprehension`, `sa-ss-adapt-multilingual-instruments`, `sa-ss-validate-questionnaire-routing`, `sa-ss-pilot-survey-instruments`, `sa-ss-design-survey-experiments` |
| Qualitative inquiry and mixed-method integration | `sa-ss-design-qualitative-sampling`, `sa-ss-develop-qualitative-codebooks`, `sa-ss-trace-social-processes`, `sa-ss-analyze-deviant-cases`, `sa-ss-integrate-mixed-method-evidence`, `sa-ss-audit-qualitative-ai-assistance` |
| Sampling, population data, and survey estimation | `sa-ss-design-population-samples`, `sa-ss-calibrate-survey-weights`, `sa-ss-estimate-survey-populations`, `sa-ss-harmonize-social-data`, `sa-ss-study-nonresponse-and-attrition`, `sa-ss-audit-social-data-provenance` |
| Measurement, psychometrics, and missing observations | `sa-ss-evaluate-construct-validity`, `sa-ss-analyze-scale-reliability`, `sa-ss-test-measurement-comparability`, `sa-ss-study-item-information`, `sa-ss-impute-social-observations`, `sa-ss-compare-operationalizations` |
| Causal identification and policy evaluation | `sa-ss-identify-causal-effects`, `sa-ss-analyze-randomized-social-studies`, `sa-ss-match-and-weight-observational-studies`, `sa-ss-evaluate-staggered-policies`, `sa-ss-evaluate-threshold-policies`, `sa-ss-construct-synthetic-policy-controls`, `sa-ss-estimate-heterogeneous-policy-effects`, `sa-ss-challenge-causal-assumptions` |
| Statistical models, uncertainty, and interpretation | `sa-ss-fit-social-outcome-models`, `sa-ss-model-hierarchical-social-data`, `sa-ss-model-social-event-histories`, `sa-ss-fit-bayesian-social-models`, `sa-ss-interpret-social-model-contrasts`, `sa-ss-compare-social-predictors` |
| AI-assisted coding, text analysis, and social measurement | `sa-ss-define-ai-social-measures`, `sa-ss-build-social-text-corpora`, `sa-ss-audit-llm-social-annotations`, `sa-ss-study-social-topics`, `sa-ss-classify-social-text`, `sa-ss-test-synthetic-respondent-validity` |
| Spatial processes and social networks | `sa-ss-construct-spatial-social-data`, `sa-ss-study-spatial-dependence`, `sa-ss-model-spatial-social-processes`, `sa-ss-construct-social-networks`, `sa-ss-model-social-tie-formation`, `sa-ss-study-temporal-social-networks` |
| Social mechanisms and policy simulation | `sa-ss-design-social-agent-models`, `sa-ss-calibrate-social-simulations`, `sa-ss-encode-policy-rules`, `sa-ss-simulate-policy-reforms`, `sa-ss-audit-policy-entity-mappings`, `sa-ss-study-distributional-policy-scenarios` |
| Evidence synthesis, transport, and policy reasoning | `sa-ss-synthesize-social-study-effects`, `sa-ss-audit-evidence-selection`, `sa-ss-study-social-effect-transport`, `sa-ss-integrate-policy-evidence`, `sa-ss-design-social-replications`, `sa-ss-write-social-discovery-dossiers` |
| Independent validation and discovery confirmation | `sa-ss-verify-social-reference-cases`, `sa-ss-audit-social-leakage`, `sa-ss-challenge-social-findings`, `sa-ss-confirm-social-discoveries`, `sa-ss-reproduce-social-research`, `sa-ss-prioritize-social-discovery-experiments` |

## Data Generation, Verification and Analysis extension

Start with `sa-dgv-lead-discovery` for a broad data study.

| Category | Public skills |
|---|---|
| Research questions, data mechanisms, and study design | `sa-dgv-lead-discovery`, `sa-dgv-form-data-hypotheses`, `sa-dgv-specify-data-use-contracts`, `sa-dgv-design-generation-benchmarks`, `sa-dgv-audit-documented-data-operations`, `sa-dgv-freeze-data-study` |
| Text and tabular formatting, schemas, and interchange | `sa-dgv-format-tabular-research-data`, `sa-dgv-format-text-research-data`, `sa-dgv-design-tabular-schemas`, `sa-dgv-format-structured-text-records`, `sa-dgv-format-sequences-and-panels`, `sa-dgv-format-relational-data`, `sa-dgv-verify-data-interchange`, `sa-dgv-format-training-and-evaluation-data` |
| Feature engineering, representations, and leakage control | `sa-dgv-design-scientific-features`, `sa-dgv-engineer-tabular-features`, `sa-dgv-engineer-text-features`, `sa-dgv-engineer-semantic-representations`, `sa-dgv-engineer-temporal-and-relational-features`, `sa-dgv-fit-features-without-leakage`, `sa-dgv-select-and-ablate-features`, `sa-dgv-validate-feature-stability` |
| Controlled simulation and scientific test data | `sa-dgv-design-data-generating-processes`, `sa-dgv-simulate-dependence-and-clusters`, `sa-dgv-simulate-missingness-and-label-noise`, `sa-dgv-generate-scientific-test-fixtures`, `sa-dgv-study-simulation-error`, `sa-dgv-construct-adversarial-data-cases` |
| Tabular, relational, and sequential generation | `sa-dgv-fit-tabular-generators`, `sa-dgv-generate-constrained-tables`, `sa-dgv-generate-relational-datasets`, `sa-dgv-generate-sequential-datasets`, `sa-dgv-synthesize-statistical-microdata`, `sa-dgv-study-synthetic-augmentation` |
| Text and mixed structured-data generation | `sa-dgv-design-text-generation-studies`, `sa-dgv-generate-source-grounded-text`, `sa-dgv-generate-dialogues-and-preferences`, `sa-dgv-generate-mixed-structured-records`, `sa-dgv-generate-multilingual-text`, `sa-dgv-control-generation-diversity` |
| Structural verification and executable data contracts | `sa-dgv-verify-data-contracts`, `sa-dgv-verify-cross-field-consistency`, `sa-dgv-test-data-transformation-properties`, `sa-dgv-verify-data-repairs`, `sa-dgv-verify-generated-factual-support`, `sa-dgv-verify-record-and-split-identities` |
| Curation, deduplication, and annotation quality | `sa-dgv-deduplicate-research-corpora`, `sa-dgv-curate-text-quality`, `sa-dgv-audit-label-quality`, `sa-dgv-design-human-data-review`, `sa-dgv-audit-data-selection-effects`, `sa-dgv-record-generation-and-curation-lineage` |
| Fidelity, diversity, and downstream utility | `sa-dgv-measure-tabular-fidelity`, `sa-dgv-evaluate-real-data-utility`, `sa-dgv-measure-text-diversity-and-coverage`, `sa-dgv-evaluate-subgroup-data-quality`, `sa-dgv-study-data-drift`, `sa-dgv-study-quality-tradeoffs` |
| Disclosure risk and privacy-preserving methods | `sa-dgv-define-disclosure-threat-models`, `sa-dgv-audit-synthetic-disclosure`, `sa-dgv-detect-and-transform-personal-data`, `sa-dgv-design-private-generation-training`, `sa-dgv-analyze-private-statistics`, `sa-dgv-verify-privacy-accounting-scope` |
| Statistical, predictive, and semantic analysis | `sa-dgv-analyze-tabular-relationships`, `sa-dgv-analyze-text-patterns`, `sa-dgv-analyze-semantic-structure`, `sa-dgv-build-data-task-baselines`, `sa-dgv-calibrate-analysis-metrics`, `sa-dgv-interpret-data-analysis-findings` |
| Independent checks and discovery confirmation | `sa-dgv-verify-independent-data-references`, `sa-dgv-run-metamorphic-data-studies`, `sa-dgv-challenge-data-findings`, `sa-dgv-confirm-data-discoveries`, `sa-dgv-reproduce-data-studies`, `sa-dgv-prioritize-next-data-experiments` |

# Economics specialist routing

Start from the question and mechanism; load only the needed bundles. Every entry is self-contained. Resolve optional cross-domain names through the installed host catalog rather than assuming sibling paths exist.

## Economic inquiry, ideation and study design

- `sa-econ-lead-discovery`: investigate a broad economic question through a bounded scientific cycle.
- `sa-econ-generate-research-ideas`: develop original and testable economics questions with social value.
- `sa-econ-build-economic-mechanisms`: turn economic intuition into falsifiable mechanisms.
- `sa-econ-design-identification`: choose credible variation for an economic estimand.
- `sa-econ-design-economic-studies`: freeze a feasible economic research protocol.
- `sa-econ-map-economic-evidence`: synthesize economic evidence into a decision-relevant research gap.

## Economic data, vintages and measurement

- `sa-econ-acquire-economic-data`: retrieve economic series with reproducible metadata.
- `sa-econ-construct-real-time-vintages`: reconstruct information available at an economic decision date.
- `sa-econ-harmonize-prices-and-units`: make economic quantities comparable without changing their meaning.
- `sa-econ-build-economic-panels`: construct panels with transparent cohort and timing semantics.
- `sa-econ-analyze-economic-surveys`: estimate population economic quantities using survey design.
- `sa-econ-engineer-economic-measures`: construct economic features and text measurements without timing leakage.

## Econometric estimation and inference

- `sa-econ-estimate-economic-regressions`: estimate economic associations with justified specifications.
- `sa-econ-estimate-panel-models`: separate within-unit variation from between-unit comparisons.
- `sa-econ-estimate-instrumental-variables`: estimate an IV estimand with credible instruments and weak-identification checks.
- `sa-econ-design-economic-inference`: align economic uncertainty with sampling and assignment.
- `sa-econ-interpret-economic-effects`: translate fitted models into meaningful economic contrasts.
- `sa-econ-diagnose-economic-specifications`: distinguish specification failure from substantive economic mechanisms.

## Causal inference and policy evaluation

- `sa-econ-evaluate-staggered-policies`: estimate cohort-time effects under credible comparison groups.
- `sa-econ-evaluate-cutoff-policies`: estimate local policy effects at eligibility thresholds.
- `sa-econ-design-cutoff-study-power`: plan RD studies and multiple-cutoff comparisons.
- `sa-econ-estimate-synthetic-policy-controls`: evaluate aggregate interventions with credible donor comparisons.
- `sa-econ-estimate-heterogeneous-effects`: study treatment-effect variation without overfitting policy groups.
- `sa-econ-analyze-causal-sensitivity`: quantify how identifying-assumption violations change conclusions.
- `sa-econ-evaluate-randomized-programs`: analyze economic experiments with assignment-consistent inference.

## Economic forecasting and financial dynamics

- `sa-econ-design-economic-forecasts`: evaluate economic forecasts under genuine information constraints.
- `sa-econ-fit-economic-time-series`: model economic dynamics with transparent statistical baselines.
- `sa-econ-analyze-multivariate-dynamics`: estimate joint economic dynamics and distinguish reduced-form from structural shocks.
- `sa-econ-model-economic-volatility`: estimate volatility and risk under explicit distributional assumptions.
- `sa-econ-study-forecast-instability`: diagnose revisions, regime changes and forecast ranking reversals.

## Computational macroeconomics and structural models

- `sa-econ-solve-dynamic-economic-models`: solve economic decision problems with verified numerical accuracy.
- `sa-econ-model-household-heterogeneity`: study household risk, constraints and distributional responses.
- `sa-econ-analyze-sequence-space-equilibria`: study heterogeneous-agent equilibrium responses using sequence-space methods.
- `sa-econ-design-dsge-model-studies`: specify and verify DSGE model experiments.
- `sa-econ-study-fiscal-transition-paths`: analyze overlapping-generations fiscal reforms.
- `sa-econ-validate-structural-counterfactuals`: challenge structural predictions before economic interpretation.

## Industrial organization, choice and market behavior

- `sa-econ-estimate-product-demand`: estimate demand with defensible markets and instruments.
- `sa-econ-estimate-discrete-choice`: model individual choice with justified utility and normalization.
- `sa-econ-evaluate-market-counterfactuals`: simulate pricing, merger and entry scenarios.
- `sa-econ-analyze-market-power`: study concentration, markups and distributional burden.
- `sa-econ-analyze-economic-games`: derive and challenge strategic equilibrium mechanisms.

## Tax-benefit systems, inequality and poverty

- `sa-econ-model-tax-benefit-reforms`: simulate tax-benefit changes under a verified jurisdiction and year.
- `sa-econ-measure-inequality-and-poverty`: estimate distributional outcomes with meaningful income concepts.
- `sa-econ-analyze-reform-incidence`: identify who gains, who loses and who finances a reform.
- `sa-econ-study-take-up-and-incentives`: analyze benefit participation, effective tax rates and behavioral margins.
- `sa-econ-compare-social-welfare`: evaluate distributional tradeoffs under explicit ethical assumptions.

## Regional economics, spillovers and environmental accounts

- `sa-econ-analyze-spatial-economic-effects`: model regional dependence with transparent spatial structure.
- `sa-econ-study-policy-spillovers`: test whether policy effects propagate across units or markets.
- `sa-econ-analyze-input-output-footprints`: trace sectoral economic and environmental dependencies.
- `sa-econ-design-just-transition-studies`: evaluate climate and sectoral transitions with distributional consequences.

## Economic optimization, equilibrium and planning

- `sa-econ-formulate-economic-planning`: translate economic allocation problems into testable optimization models.
- `sa-econ-verify-economic-solvers`: check optimization and equilibrium calculations before interpretation.
- `sa-econ-model-economic-equilibrium`: construct and validate equilibrium or CGE scenarios.
- `sa-econ-study-economic-robust-decisions`: choose economic actions under uncertain parameters and models.

## Welfare-oriented economic policy development

- `sa-econ-develop-economic-policy`: turn economic evidence into implementable welfare-oriented policy options.
- `sa-econ-design-anti-poverty-policy`: compare policies intended to reduce deprivation and inequality.
- `sa-econ-design-labor-and-service-policy`: evaluate interventions in jobs, skills and essential-service access.
- `sa-econ-assess-policy-cost-effectiveness`: compare economic policy benefits and resource costs.
- `sa-econ-audit-policy-implementation`: test whether a policy can reach intended beneficiaries.
- `sa-econ-design-policy-pilots`: test policy options with credible learning and harm detection.
- `sa-econ-communicate-policy-evidence`: write actionable policy advice with traceable evidence and tradeoffs.

## Independent validation, replication and discovery

- `sa-econ-replicate-economic-research`: reproduce economic findings and explain discrepancies.
- `sa-econ-challenge-economic-findings`: attempt to refute a preferred economic result.
- `sa-econ-confirm-economic-discoveries`: test selected economic findings under frozen independent evaluation.
- `sa-econ-verify-economic-accounting`: check economic results against accounting identities and unit transformations.
- `sa-econ-prioritize-economic-learning`: choose the next economic study by decision and scientific value.

## Optional cross-domain work

Use existing DGV workflows for general formatting, feature fitting and privacy; social-science workflows for qualitative/measurement and human-subject design; data-engineering workflows for ingestion/lineage. Keep economics estimands, legal periods, units, prices, financing and welfare semantics attached. If optional bundles are absent, complete supported local work and report the missing operation.

# Finance specialist routing

Start with the question and institutional/financial mechanism. Load only the needed bundles; each is self-contained. Resolve optional cross-domain bundles through the installed host catalog.

## Financial inquiry, ideation and study design

- `sa-fin-lead-discovery`: investigate a financial question through a bounded scientific cycle.
- `sa-fin-generate-research-ideas`: develop original finance questions with institutional and social value.
- `sa-fin-build-financial-mechanisms`: translate financial intuition into falsifiable behavioral and institutional models.
- `sa-fin-design-financial-identification`: choose credible evidence for a financial causal question.
- `sa-fin-design-financial-studies`: freeze a feasible financial research protocol.
- `sa-fin-map-financial-evidence`: synthesize financial findings into a tractable institutional research gap.

## Point-in-time financial data and measurement

- `sa-fin-acquire-financial-data`: retrieve financial data with auditable definitions and source identities.
- `sa-fin-build-point-in-time-panels`: construct financial panels using information available at each decision.
- `sa-fin-harmonize-financial-conventions`: preserve instrument and market meaning across financial calculations.
- `sa-fin-audit-financial-universes`: detect survivorship and entity-selection bias in finance datasets.
- `sa-fin-engineer-financial-measures`: construct interpretable financial features without timing leakage.
- `sa-fin-audit-finance-source-coverage`: select documented financial operations without overstating collected evidence.

## Pricing, fixed income and numerical risk

- `sa-fin-construct-financial-curves`: build discount, forward and credit curves with verified conventions.
- `sa-fin-price-fixed-income-contracts`: value bonds and swaps with transparent cash-flow accounting.
- `sa-fin-price-financial-derivatives`: compare derivative valuation methods under explicit model assumptions.
- `sa-fin-calibrate-financial-models`: estimate pricing-model parameters without hiding identification or numerical failures.
- `sa-fin-verify-sensitivities-and-hedges`: test financial risk sensitivities and hedge behavior.
- `sa-fin-analyze-exposure-and-xva`: study counterparty exposure and XVA under explicit contracts and scenarios.

## Portfolio allocation, liabilities and objectives

- `sa-fin-design-investment-objectives`: formulate portfolio objectives tied to beneficiaries and liabilities.
- `sa-fin-estimate-financial-risk-inputs`: estimate returns, covariance and tail inputs with honest uncertainty.
- `sa-fin-optimize-financial-portfolios`: solve portfolio allocations with verified objectives and feasible constraints.
- `sa-fin-study-rebalancing-and-liquidity`: compare dynamic allocation policies under realistic trading frictions.
- `sa-fin-evaluate-allocation-robustness`: test whether portfolio choices survive uncertainty and objective changes.

## Empirical asset pricing, dynamics and inference

- `sa-fin-estimate-asset-pricing-models`: test financial factor models with consistent returns and inference.
- `sa-fin-analyze-financial-time-series`: study financial dynamics with transparent statistical baselines.
- `sa-fin-model-volatility-and-dependence`: study financial volatility and changing asset dependence.
- `sa-fin-measure-financial-performance`: calculate interpretable risk-adjusted financial outcomes.
- `sa-fin-design-financial-inference`: align finance uncertainty with dependence and researcher selection.
- `sa-fin-study-market-microstructure`: investigate liquidity, jumps and intraday financial mechanisms.

## Strategy research, execution and backtest integrity

- `sa-fin-design-strategy-research`: test a proposed financial mechanism without overfitting a strategy search.
- `sa-fin-verify-backtest-accounting`: check trading simulation cash, positions and P&L.
- `sa-fin-audit-backtest-leakage`: detect future information and selection artifacts in financial backtests.
- `sa-fin-model-order-execution`: study execution assumptions with latency, queue and liquidity sensitivity.
- `sa-fin-evaluate-net-strategy-capacity`: study whether strategy gains survive costs, financing and scale.
- `sa-fin-challenge-strategy-discoveries`: attempt to refute a selected financial strategy finding.

## Credit, household finance and consumer outcomes

- `sa-fin-define-credit-outcomes`: specify credit-risk and consumer-outcome targets.
- `sa-fin-estimate-credit-risk`: build and validate credit-risk models on an explicit population.
- `sa-fin-model-default-and-prepayment-time`: study time-to-event credit outcomes under censoring.
- `sa-fin-audit-credit-access-and-harm`: evaluate credit models and rules for exclusion and borrower burden.
- `sa-fin-study-household-financial-resilience`: analyze household liquidity, debt and consumption protection.

## Insurance, loss distributions and reserving

- `sa-fin-construct-claims-triangles`: prepare insurance loss data with consistent exposure and valuation dates.
- `sa-fin-estimate-insurance-reserves`: compare reserving methods under explicit loss-development assumptions.
- `sa-fin-model-insurance-losses`: study frequency, severity and aggregate insurance losses.
- `sa-fin-quantify-reserve-uncertainty`: separate process, parameter and model uncertainty in reserves.
- `sa-fin-evaluate-insurance-institutions`: compare insurance solvency and policyholder protection outcomes.

## Institutional resilience and systemic finance

- `sa-fin-reconstruct-financial-networks`: build financial exposure networks with accountable uncertainty.
- `sa-fin-model-contagion-and-fire-sales`: test financial transmission mechanisms in systemic stress.
- `sa-fin-design-financial-stress-tests`: construct interpretable institution and system stress exercises.
- `sa-fin-study-bank-funding-and-liquidity`: analyze funding fragility and liquidity protection mechanisms.
- `sa-fin-evaluate-institutional-resilience`: compare financial institutions using resilience, service and accountability outcomes.

## Climate finance and transition risk

- `sa-fin-design-climate-finance-studies`: formulate financial climate-risk questions with explicit evidence boundaries.
- `sa-fin-map-climate-financial-exposures`: link climate scenarios and financial exposures without unit or timing errors.
- `sa-fin-simulate-transition-risk`: study conditional transition losses and financial feedback.
- `sa-fin-study-physical-financial-risk`: evaluate financial consequences of physical hazards.
- `sa-fin-evaluate-just-financial-transitions`: compare transition-finance policies for resilience and human outcomes.

## Financial policy and institutional improvement

- `sa-fin-develop-financial-policy`: design evidence-led financial policies that improve institutions and human welfare.
- `sa-fin-design-prudential-policy`: compare financial resilience policies under explicit institutional constraints.
- `sa-fin-design-consumer-finance-policy`: compare financial rules for consumer protection and meaningful access.
- `sa-fin-study-incentives-and-governance`: investigate institutional incentives, accountability and risk transfer.
- `sa-fin-design-financial-inclusion-policy`: improve useful financial access without shifting hidden risks to users.
- `sa-fin-compare-financial-policy-incidence`: trace policy gains, losses and risk transfers across financial stakeholders.
- `sa-fin-design-financial-policy-pilots`: test institutional financial reforms with credible learning and harm detection.
- `sa-fin-communicate-financial-policy-evidence`: write accountable financial-policy advice with traceable tradeoffs.

## Independent validation, replication and confirmation

- `sa-fin-verify-financial-reference-cases`: check finance calculations against independent identities and tiny cases.
- `sa-fin-replicate-financial-research`: reproduce finance findings and explain data or implementation discrepancies.
- `sa-fin-challenge-financial-findings`: attempt to refute a preferred financial mechanism or policy conclusion.
- `sa-fin-confirm-financial-discoveries`: test selected finance findings under frozen independent evaluation.
- `sa-fin-prioritize-financial-learning`: choose the next finance study by scientific and institutional value.

## Cross-domain studies

Use installed economics workflows for detailed identification/welfare analysis, DGV workflows for general formatting, feature fitting and privacy, social-science workflows for qualitative/human-subject design, and data-engineering workflows for ingestion/lineage. Keep finance timing, contracts, costs and institutional objectives attached. If optional bundles are unavailable, complete supported independent work and state the precise missing operation.

# Physics specialist routing

Start with the physical question and rival mechanisms. Load only needed bundles. Each carries its local scientific contract, method card, source excerpts and templates.

## Physical inquiry, ideation and study design

- `sa-phy-lead-discovery`: investigate a physical question through a bounded scientific cycle.
- `sa-phy-generate-research-ideas`: develop original and testable physical research questions.
- `sa-phy-build-competing-physical-models`: translate physical intuition into competing quantitative mechanisms.
- `sa-phy-design-physical-studies`: freeze an informative physics experiment or simulation protocol.
- `sa-phy-select-discriminating-observables`: choose measurements that separate rival physical explanations.
- `sa-phy-audit-physics-source-support`: choose documented physical operations without overstating the compact source archive.

## Equations, units, symmetries and analytical reasoning

- `sa-phy-specify-physical-models`: make governing equations and physical assumptions explicit.
- `sa-phy-verify-units-and-conventions`: prevent dimensional, sign and normalization errors in physics.
- `sa-phy-nondimensionalize-physical-systems`: identify controlling scales and dimensionless physical regimes.
- `sa-phy-derive-and-check-physical-relations`: combine symbolic derivations with independent numerical checks.
- `sa-phy-analyze-symmetries-and-conservation`: derive and test physical invariants and selection rules.
- `sa-phy-study-limits-and-precision`: separate asymptotic physics from floating-point or cancellation artifacts.

## Numerical solvers, differentiation and scalable computation

- `sa-phy-solve-physical-linear-systems`: solve discretized physical equations with justified numerical diagnostics.
- `sa-phy-solve-physical-eigenproblems`: calculate and track physically meaningful eigenmodes.
- `sa-phy-integrate-physical-dynamics`: choose and validate time integration for physical systems.
- `sa-phy-differentiate-physical-models`: verify gradients and sensitivities in physical inference or design.
- `sa-phy-analyze-numerical-error-budgets`: separate numerical error sources before physical claims.
- `sa-phy-scale-reproducible-physics-computation`: scale physical calculations without changing scientific semantics.

## Continuum models, discretization and multiphysics

- `sa-phy-derive-weak-physical-formulations`: translate governing PDEs into consistent weak formulations.
- `sa-phy-design-meshes-and-boundaries`: preserve geometry and boundary meaning in discretized physics.
- `sa-phy-solve-finite-element-physics`: compare finite-element solutions with verified physical observables.
- `sa-phy-solve-spectral-physical-systems`: study PDE dynamics with controlled spectral truncation.
- `sa-phy-couple-physical-subsystems`: construct consistent multiphysics couplings.
- `sa-phy-test-reduced-physical-models`: evaluate whether a reduced model preserves the relevant physics.

## Electromagnetics, photonics and scattering

- `sa-phy-simulate-electromagnetic-fields`: study Maxwell dynamics with verified boundaries and normalization.
- `sa-phy-study-photonic-bands`: investigate periodic electromagnetic modes and gaps.
- `sa-phy-solve-boundary-electromagnetics`: study scattering or electrostatics with boundary-element methods.
- `sa-phy-measure-scattering-and-resonances`: extract electromagnetic observables without normalization artifacts.
- `sa-phy-design-and-challenge-photonic-structures`: test physical design hypotheses with verified sensitivities and independent conditions.

## Atomistics, materials and thermodynamic evidence

- `sa-phy-simulate-atomistic-dynamics`: study atomic motion under explicit interaction and ensemble assumptions.
- `sa-phy-estimate-thermodynamic-observables`: infer thermodynamic quantities from correlated physical samples.
- `sa-phy-study-electronic-structure`: compare electronic-structure predictions under controlled approximation and convergence.
- `sa-phy-analyze-crystals-and-phases`: study structural and phase hypotheses with explicit reference states.
- `sa-phy-study-vibrations-and-phonons`: investigate vibrational spectra and stability with controlled force constants.
- `sa-phy-analyze-molecular-transport`: extract dynamical correlations and transport observables from trajectories.

## Quantum dynamics, transport and many-body models

- `sa-phy-construct-quantum-models`: build Hamiltonians and operators with verified conventions.
- `sa-phy-simulate-open-quantum-dynamics`: study dissipation and coherence under explicit open-system assumptions.
- `sa-phy-study-quantum-many-body-states`: compare many-body ground or excited states with controlled approximation.
- `sa-phy-study-quantum-transport`: test transport mechanisms in tight-binding systems.
- `sa-phy-study-quantum-quenches`: investigate nonequilibrium quantum dynamics with controlled time and state truncation.
- `sa-phy-interpret-quantum-observables`: connect quantum numerical outputs to physical and measurable claims.

## Fluids, diffusion and conservation-law dynamics

- `sa-phy-solve-conservation-laws`: study wave and flux dynamics with verified conservation.
- `sa-phy-study-incompressible-flow`: investigate viscous flow under controlled pressure and boundary treatment.
- `sa-phy-study-compressible-waves`: investigate compressible flow and wave mechanisms.
- `sa-phy-study-diffusion-and-phase-fields`: test transport and phase-field mechanisms with conservation and scale checks.
- `sa-phy-challenge-flow-closures`: evaluate turbulence or transport closures against discriminating evidence.

## Particle transport, detectors and event evidence

- `sa-phy-simulate-particle-transport`: study particle passage through matter with controlled physical settings.
- `sa-phy-model-detector-response`: connect particle-level simulation to measured detector observables.
- `sa-phy-analyze-weighted-physical-events`: estimate event observables with consistent weights and selections.
- `sa-phy-test-physical-signal-models`: evaluate candidate signals with nuisance and selection-aware inference.
- `sa-phy-preserve-ragged-event-data`: maintain event meaning through nested arrays and ROOT interoperability.

## Astrophysics, gravitation and plasma physics

- `sa-phy-verify-space-time-coordinates`: preserve astronomical coordinate and time semantics.
- `sa-phy-study-gravitational-dynamics`: investigate N-body mechanisms with controlled integrators and conservation.
- `sa-phy-analyze-astrophysical-fields`: extract physical observables from mesh and particle simulations.
- `sa-phy-study-solar-observations`: investigate solar measurements with calibration and geometry context.
- `sa-phy-evaluate-plasma-regimes`: use plasma formulas under explicit physical validity conditions.
- `sa-phy-simulate-kinetic-plasmas`: study particle-in-cell dynamics with controlled numerical artifacts.
- `sa-phy-test-plasma-instabilities`: discriminate plasma wave or instability mechanisms.

## Experiments, calibration, inverse problems and uncertainty

- `sa-phy-design-calibrated-physical-measurements`: link physical quantities to apparatus and traceable calibration.
- `sa-phy-fit-identifiable-physical-models`: infer physical parameters with explicit measurement and nuisance models.
- `sa-phy-quantify-physical-uncertainty`: propagate correlated statistical and systematic uncertainties.
- `sa-phy-perform-bayesian-physical-inference`: study physical parameter uncertainty with explicit priors and validated sampling.
- `sa-phy-design-physical-inverse-studies`: infer hidden physical structure without confusing regularization with evidence.
- `sa-phy-design-next-physical-experiments`: choose measurements that reduce consequential physical uncertainty.

## Physical verification, replication and discovery confirmation

- `sa-phy-verify-physical-reference-cases`: check physics calculations against independent analytic or tiny numerical references.
- `sa-phy-challenge-physical-findings`: attempt to refute a preferred physical mechanism or discovery claim.
- `sa-phy-confirm-physical-discoveries`: test selected physical findings under frozen independent confirmation.
- `sa-phy-replicate-physics-studies`: reproduce physical results and attribute discrepancies.
- `sa-phy-audit-physical-discovery-evidence`: match physics claims to the strongest evidence actually obtained.
- `sa-phy-prioritize-physics-learning`: choose the next physics study by explanatory value and feasibility.

## Cross-domain studies

Resolve optional installed data-engineering/DGV specialists for general ingestion, lineage and representation, and specialized QML/QEC/QKD bundles for their specific questions. Preserve physical units, regimes and evidence levels across handoffs. Missing optional bundles do not prevent supported independent work.

# Biology specialist routing

Start with the biological question, experimental units and competing explanations. Load only needed bundles. Each carries its scientific contract, method card, exact source pointers and templates.

## Biological inquiry, ideation and competing mechanisms

- `sa-bio-lead-discovery`: investigate a biological question through a bounded scientific cycle.
- `sa-bio-generate-research-ideas`: develop original and testable questions from biological evidence.
- `sa-bio-build-biological-mechanisms`: translate biological intuition into rival quantitative models.
- `sa-bio-map-biological-evidence`: synthesize biological studies into a tractable research gap.
- `sa-bio-select-discriminating-readouts`: choose measurements that separate biological mechanisms.
- `sa-bio-audit-biological-source-support`: select documented biological methods without overstating archive coverage.

## Biological study design, measurement and statistical inference

- `sa-bio-design-biological-studies`: freeze an informative biological experiment or computational study.
- `sa-bio-resolve-biological-replication`: identify experimental units and avoid biological pseudoreplication.
- `sa-bio-audit-batch-and-confounding`: separate biological variation from batch and selection artifacts.
- `sa-bio-model-biological-measurements`: link latent biological quantities to imperfect assay observations.
- `sa-bio-perform-biological-inference`: estimate biological effects with uncertainty and dependence-aware diagnostics.
- `sa-bio-design-next-biological-experiments`: choose a feasible next study that distinguishes biological explanations.

## Sequence interpretation, variants and genomic coordinates

- `sa-bio-validate-biological-sequences`: preserve biological sequence meaning during parsing and transformation.
- `sa-bio-audit-genomic-coordinates`: prevent reference and interval errors in genomic comparisons.
- `sa-bio-audit-sequencing-evidence`: assess read-level support for a genomic observation.
- `sa-bio-interpret-genotype-data`: construct valid genotype summaries from variant files.
- `sa-bio-compare-sequences-and-annotations`: test biological sequence similarities without overstating function.

## Bulk expression, contrasts and functional interpretation

- `sa-bio-construct-omics-study-objects`: align assay matrices with biological samples and features.
- `sa-bio-estimate-differential-expression`: estimate condition-dependent gene expression with biological replication.
- `sa-bio-design-omics-contrasts`: translate biological comparisons into identifiable statistical contrasts.
- `sa-bio-challenge-omics-normalization`: assess whether normalization changes the biological question.
- `sa-bio-test-functional-enrichment`: interpret gene sets with valid backgrounds and selection-aware inference.
- `sa-bio-infer-molecular-activities`: estimate functional activity proxies from omics measurements.

## Single-cell states, integration and population inference

- `sa-bio-audit-single-cell-quality`: evaluate cell-level quality without erasing biological states.
- `sa-bio-model-single-cell-variation`: separate technical sampling from cellular and donor variation.
- `sa-bio-identify-cell-states`: define reproducible cellular states with uncertainty.
- `sa-bio-integrate-cellular-datasets`: align cellular datasets while preserving the target biological variation.
- `sa-bio-estimate-cell-population-effects`: compare cellular abundance and expression across biological conditions.
- `sa-bio-challenge-cellular-trajectories`: evaluate inferred biological progressions without confusing them with measured time.
- `sa-bio-transfer-cellular-annotations`: evaluate cell labels and models on genuinely new biological samples.

## Spatial, multimodal and perturbational evidence

- `sa-bio-align-spatial-biological-data`: preserve physical correspondence across tissue images and molecular measurements.
- `sa-bio-test-spatial-organization`: evaluate tissue organization with appropriate spatial null models.
- `sa-bio-integrate-biological-modalities`: combine molecular modalities without inventing cell correspondence.
- `sa-bio-analyze-perturbation-responses`: estimate biological responses while preserving perturbation assignment and controls.
- `sa-bio-analyze-chromatin-accessibility`: interpret accessibility patterns with valid genomic and sample conventions.
- `sa-bio-analyze-immune-repertoires`: compare receptor repertoires with explicit clonotype and sampling assumptions.

## Microbiome composition, diversity and ecological interpretation

- `sa-bio-infer-amplicon-features`: construct defensible amplicon sequence features from documented inputs.
- `sa-bio-audit-microbial-contamination`: distinguish microbial signal from sampling and laboratory contamination.
- `sa-bio-analyze-microbial-composition`: compare microbial communities without confusing relative and absolute abundance.
- `sa-bio-compare-community-diversity`: test ecological diversity with valid sampling and dependence assumptions.
- `sa-bio-test-microbial-interactions`: develop testable ecological explanations from microbial associations.

## Biological imaging, segmentation and phenotypic measurement

- `sa-bio-calibrate-biological-images`: preserve quantitative biological meaning through image processing.
- `sa-bio-segment-biological-objects`: measure cells or structures using validated segmentation.
- `sa-bio-measure-cellular-phenotypes`: estimate biological phenotypes from images without pseudoreplication.
- `sa-bio-analyze-biological-image-dynamics`: interpret time-lapse observations with calibrated tracking and sampling.
- `sa-bio-challenge-image-based-discoveries`: test whether an imaging result reflects biology or acquisition artifacts.

## Molecular representations, simulations and predictive models

- `sa-bio-standardize-molecular-representations`: preserve chemical identity in biological compound datasets.
- `sa-bio-design-biomolecular-simulations`: choose physically justified molecular simulations for a biological question.
- `sa-bio-analyze-biomolecular-dynamics`: estimate molecular observables with appropriate sampling uncertainty.
- `sa-bio-test-molecular-interactions`: evaluate structural and simulation evidence for molecular interactions.
- `sa-bio-evaluate-molecular-predictors`: test biological compound models on realistic held-out chemical data.
- `sa-bio-challenge-molecular-simulation-claims`: separate numerical sampling evidence from biological mechanism.

## Proteomic and metabolomic measurement and inference

- `sa-bio-audit-mass-spectrometry-data`: preserve measurement meaning in proteomic and metabolomic inputs.
- `sa-bio-process-molecular-features`: construct reproducible molecular features from spectra and chromatograms.
- `sa-bio-audit-protein-identification`: evaluate molecular identification and false-discovery claims.
- `sa-bio-estimate-protein-abundance-effects`: estimate biological protein changes with explicit measurement hierarchy.
- `sa-bio-integrate-proteomic-evidence`: compare protein and other omics evidence without conflating biological layers.

## Mechanistic systems biology and metabolic models

- `sa-bio-construct-biochemical-models`: translate biological reaction hypotheses into explicit dynamical models.
- `sa-bio-infer-biochemical-parameters`: estimate identifiable biochemical parameters from imperfect observations.
- `sa-bio-analyze-biochemical-dynamics`: study biological dynamical behavior with numerical and mechanistic checks.
- `sa-bio-construct-metabolic-models`: define biological assumptions and constraints for metabolic analysis.
- `sa-bio-analyze-metabolic-fluxes`: interpret feasible metabolic behaviors under explicit biological constraints.
- `sa-bio-test-biological-network-explanations`: challenge inferred regulatory or metabolic networks with discriminating evidence.

## Evolutionary inference and population-genetic simulation

- `sa-bio-define-evolutionary-sampling`: preserve ancestry and sampling meaning in evolutionary datasets.
- `sa-bio-compare-phylogenetic-hypotheses`: evaluate evolutionary relationships with explicit sequence-model assumptions.
- `sa-bio-design-population-genetic-simulations`: simulate evolutionary hypotheses with explicit demographic and mutation conventions.
- `sa-bio-audit-tree-sequence-records`: preserve tree-sequence metadata and genomic interval semantics.
- `sa-bio-test-evolutionary-explanations`: distinguish evolutionary mechanisms from demographic and measurement alternatives.
- `sa-bio-evaluate-evolutionary-transfer`: test how biological conclusions transfer across species and populations.

## Biological validation, replication and discovery decisions

- `sa-bio-verify-biological-reference-cases`: check computational methods before interpreting biological results.
- `sa-bio-challenge-biological-findings`: test favorable biological results against consequential alternative explanations.
- `sa-bio-design-orthogonal-validation`: choose independent evidence for a biological mechanism.
- `sa-bio-replicate-biological-studies`: reproduce a biological analysis and assess independent replication.
- `sa-bio-confirm-biological-discoveries`: evaluate a frozen biological claim on genuinely independent evidence.
- `sa-bio-audit-biological-discovery-evidence`: match biological claims to their actual evidential support.
- `sa-bio-prioritize-biological-learning`: choose the next research action for scientific and human value.

## Cross-domain studies

Resolve optional installed DGV/data-engineering bundles for general formatting, lineage and ingestion; social-science bundles for compatible human-study design; physics bundles for physical models and numerical methods. Retain biological meaning, units, assay conventions and replication structure. Missing optional bundles do not block supported independent work.

# Chemistry specialist routing

Start with the chemical question, system/state definitions, physical conventions and rival mechanisms. Load only needed bundles. Each carries its scientific contract, method card, exact source pointers and study/model templates.

## Chemical inquiry, ideation and discriminating studies

- `sa-chem-lead-discovery`: investigate a chemical question through a bounded scientific cycle.
- `sa-chem-generate-research-ideas`: develop original chemical questions with feasible refuting tests.
- `sa-chem-build-competing-chemical-mechanisms`: turn chemical intuition into rival quantitative explanations.
- `sa-chem-design-chemical-studies`: freeze informative chemical experiments or computational comparisons.
- `sa-chem-select-chemical-observables`: choose chemical measurements that separate mechanisms from nuisance effects.
- `sa-chem-audit-chemistry-source-support`: choose documented chemical operations without overstating source coverage.

## Chemical identity, conventions and measurement lineage

- `sa-chem-define-chemical-systems`: make chemical states and conditions explicit before comparison.
- `sa-chem-standardize-chemical-structures`: preserve molecular identity through structure parsing and normalization.
- `sa-chem-audit-chemical-units`: prevent unit and normalization errors in chemical comparisons.
- `sa-chem-construct-chemical-datasets`: align chemical measurements with sample and condition metadata.
- `sa-chem-audit-chemical-measurement-quality`: separate chemical signal from calibration and preparation artifacts.
- `sa-chem-map-chemical-representations`: test atom, topology and feature correspondence across chemical tools.

## Electronic structure, stationary points and molecular predictions

- `sa-chem-specify-electronic-states`: define physically consistent charge, spin and electronic-state calculations.
- `sa-chem-choose-electronic-structure-methods`: select quantum-chemical approximations matched to the scientific claim.
- `sa-chem-compute-comparable-chemical-energies`: compare molecular energies under matched chemical and numerical definitions.
- `sa-chem-study-molecular-stationary-points`: distinguish optimized geometries from physically relevant stationary states.
- `sa-chem-interpret-molecular-vibrations`: relate calculated normal modes to chemical and spectroscopic hypotheses.
- `sa-chem-study-electronic-excitations`: evaluate excited-state predictions with state tracking and method checks.
- `sa-chem-test-quantum-reaction-paths`: evaluate candidate chemical pathways beyond a single barrier calculation.
- `sa-chem-assess-semiempirical-models`: use approximate electronic methods within verified chemical regimes.

## Atomistic simulation, sampling and molecular interactions

- `sa-chem-design-chemical-simulations`: choose atomistic simulations that can answer a chemical question.
- `sa-chem-parameterize-chemical-models`: assign molecular interactions without losing chemical identity or validity.
- `sa-chem-verify-chemical-simulation-numerics`: separate numerical integration error from chemical-model behavior.
- `sa-chem-estimate-chemical-trajectory-observables`: derive molecular observables with dependence-aware sampling uncertainty.
- `sa-chem-test-chemical-interaction-hypotheses`: distinguish structural contacts from thermodynamic or kinetic interaction claims.
- `sa-chem-study-condensed-phase-chemistry`: evaluate molecular organization and transport under explicit physical models.

## Free energies, thermodynamic cycles and sampling evidence

- `sa-chem-design-free-energy-studies`: define a physically meaningful free-energy calculation and comparison.
- `sa-chem-estimate-free-energy-differences`: analyze equilibrium samples with justified free-energy estimators.
- `sa-chem-audit-free-energy-corrections`: reconcile standard-state, restraint and finite-system corrections.
- `sa-chem-challenge-free-energy-sampling`: test whether an apparent free-energy result survives consequential sampling failures.
- `sa-chem-compare-computed-chemical-affinities`: relate conditional free energies to experimental chemical observables.

## Chemical thermodynamics, equilibrium and property models

- `sa-chem-define-thermodynamic-states`: make chemical equilibrium and property comparisons physically comparable.
- `sa-chem-model-chemical-phase-equilibria`: study phase behavior with explicit model and stability assumptions.
- `sa-chem-evaluate-chemical-property-models`: calculate chemical properties with transparent provenance and validity ranges.
- `sa-chem-study-chemical-speciation`: evaluate how coupled equilibria change chemical state and observables.
- `sa-chem-audit-thermodynamic-consistency`: check chemical free-energy ledgers and cycles under compatible conventions.
- `sa-chem-infer-chemical-thermodynamic-parameters`: estimate thermodynamic quantities without hiding model or measurement nonidentification.

## Reaction kinetics, catalytic hypotheses and transport

- `sa-chem-construct-chemical-kinetic-models`: translate reaction hypotheses into balanced and testable kinetic models.
- `sa-chem-infer-chemical-rate-parameters`: estimate identifiable kinetic quantities from chemical measurements.
- `sa-chem-separate-reaction-and-transport`: test whether observed chemical rates reflect intrinsic kinetics or transport.
- `sa-chem-test-catalytic-mechanisms`: evaluate catalytic explanations beyond activity or fitted rate trends.
- `sa-chem-analyze-chemical-reactor-models`: interpret reactor predictions with explicit conservation and boundary assumptions.
- `sa-chem-challenge-kinetic-explanations`: test favored reaction mechanisms against consequential model alternatives.

## Solid-state, interfacial and diffraction-based chemistry

- `sa-chem-define-crystalline-chemical-models`: preserve composition and symmetry meaning in solid-state studies.
- `sa-chem-study-solid-state-electronic-structure`: compare periodic chemical predictions with matched numerical and physical assumptions.
- `sa-chem-compare-material-phase-stability`: evaluate chemical phase preferences with consistent reference and thermodynamic models.
- `sa-chem-study-lattice-vibrations`: interpret solid-state vibrational predictions with controlled numerical error.
- `sa-chem-interpret-chemical-diffraction`: evaluate structural hypotheses using calibrated diffraction and refinement.
- `sa-chem-study-chemical-interfaces`: test interfacial chemical hypotheses under explicit boundary and state assumptions.

## Spectroscopic identification, calibration and chemical quantification

- `sa-chem-process-chemical-spectra`: preserve quantitative meaning through spectral processing.
- `sa-chem-interpret-nmr-evidence`: compare chemical structural hypotheses using calibrated NMR observations.
- `sa-chem-interpret-mass-spectra`: evaluate molecular identification from mass-spectrometric evidence.
- `sa-chem-quantify-chemical-analytes`: estimate chemical abundance with valid calibration and uncertainty.
- `sa-chem-compare-chemical-structure-hypotheses`: combine independent chemical evidence without overstating structural certainty.
- `sa-chem-challenge-analytical-discoveries`: test whether an apparent chemical signal survives measurement and selection alternatives.

## Electrochemical models, impedance and battery science

- `sa-chem-define-electrochemical-conventions`: preserve physical meaning in electrochemical measurements and models.
- `sa-chem-interpret-electrochemical-impedance`: evaluate EIS models with calibrated data and identifiable physical claims.
- `sa-chem-study-battery-models`: evaluate battery predictions under explicit electrochemical and thermal assumptions.
- `sa-chem-infer-electrochemical-parameters`: estimate identifiable electrochemical quantities from controlled observations.
- `sa-chem-test-electrochemical-mechanisms`: distinguish electrochemical explanations from transport and measurement artifacts.

## Chemical prediction, optimization and prospective selection

- `sa-chem-build-chemical-predictors`: develop predictive models with chemically meaningful targets and controls.
- `sa-chem-evaluate-chemical-generalization`: test chemical models on genuinely new compounds and conditions.
- `sa-chem-design-chemical-optimization`: select informative chemical experiments under explicit objectives and constraints.
- `sa-chem-challenge-chemical-model-explanations`: test whether predictive chemical features support an explanatory claim.
- `sa-chem-evaluate-chemical-candidate-impact`: compare chemical candidates using measured usefulness and human/environmental consequences.

## Chemical verification, replication and discovery confirmation

- `sa-chem-verify-chemical-reference-cases`: check calculations and chemical data operations before interpreting results.
- `sa-chem-challenge-chemical-findings`: test favorable chemical results against consequential competing explanations.
- `sa-chem-design-orthogonal-chemical-validation`: choose independent evidence for chemical identity, properties or mechanisms.
- `sa-chem-replicate-chemical-studies`: reproduce chemical analyses and assess independent experimental replication.
- `sa-chem-confirm-chemical-discoveries`: evaluate a frozen chemical claim on genuinely independent evidence.
- `sa-chem-audit-chemical-discovery-evidence`: match chemical discovery claims to their actual evidence and next research value.

## Cross-domain studies

Resolve optional installed physics bundles for physical/numerical models, biology bundles for biochemical evidence, and data-engineering/DGV bundles for ingestion, lineage and representation. Preserve chemical state, units, standard states, independent-unit structure and evidence levels across handoffs. Missing optional bundles do not block supported independent reasoning.

# ML/GPU research routes

- `sa-develop-cuda-python-kernels` — develop and validate a bounded CUDA kernel experiment.
- `sa-accelerate-array-computations` — test whether CuPy array operations improve a numerical workload.
- `sa-compile-numerical-python` — evaluate Numba compilation and CPU parallelism for a numerical method.
- `sa-deploy-openvino-models` — evaluate an OpenVINO deployment under matched accuracy and resource requirements.
- `sa-model-tabular-data-catboost` — test tabular prediction hypotheses with CatBoost.
- `sa-study-class-imbalance` — compare imbalance treatments without changing the evaluation population.
- `sa-forecast-with-sktime` — compare time-series explanations through leakage-safe forecasting experiments.
- `sa-augment-visual-evidence` — test visual augmentation while preserving annotation and scientific meaning.
- `sa-study-differentiable-vision` — test geometric or image-processing hypotheses with Kornia.
- `sa-train-detection-models` — compare object-detection or instance-segmentation hypotheses with MMDetection.
- `sa-extract-linguistic-evidence` — build and validate a spaCy extraction or linguistic annotation pipeline.
- `sa-study-semantic-corpora` — compare topic or semantic-representation hypotheses with Gensim.
- `sa-specify-gymnasium-experiments` — define and verify an RL environment contract with Gymnasium.
- `sa-study-control-baselines` — compare documented RL baselines with Stable-Baselines3.
- `sa-build-torchrl-learning-loops` — construct and verify a TorchRL learning loop with explicit trajectory semantics.
- `sa-scale-rllib-experiments` — test RLlib scaling without changing the learning experiment.
- `sa-model-probability-pyro` — compare probabilistic explanations using Pyro.
- `sa-model-probability-numpyro` — fit and challenge probabilistic models with NumPyro and JAX.
- `sa-study-gaussian-processes` — test function and uncertainty assumptions with GPyTorch.
- `sa-design-bayesian-experiments` — select informative feasible experiments with BoTorch.
