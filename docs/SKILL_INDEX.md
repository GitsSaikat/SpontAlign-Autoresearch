# Skill index

Generated from [catalog.json](../catalog.json) (`1077` skills across `186` categories). Load only the standalone component(s) or skill(s) needed for the task — see [components.json](../components.json) and [AGENT_INSTALL.md](AGENT_INSTALL.md).

## 000-autoresearch-skill

| Skill | Purpose |
|---|---|
| [sa-lead-research](../000-autoresearch-skill/sa-lead-research/SKILL.md) | Coordinate a bounded research project or resume an existing investigation across disciplines |
| [sa-design-study-protocols](../000-autoresearch-skill/sa-design-study-protocols/SKILL.md) | Choose and prerecord a study design across research disciplines |
| [sa-resume-bounded-research](../000-autoresearch-skill/sa-resume-bounded-research/SKILL.md) | Recover interrupted research work without repeating completed actions |
| [sa-verify-constrained-research-plans](../000-autoresearch-skill/sa-verify-constrained-research-plans/SKILL.md) | formulate and verify constrained experiment or resource plans with OR-Tools CP-SAT |

## 001-model-architecture

| Skill | Purpose |
|---|---|
| [sa-train-litgpt](../001-model-architecture/sa-train-litgpt/SKILL.md) | Implement, adapt, or debug a LitGPT model workflow |
| [sa-build-mamba](../001-model-architecture/sa-build-mamba/SKILL.md) | Build or compare a selective state-space sequence model with Mamba |
| [sa-experiment-nanogpt](../001-model-architecture/sa-experiment-nanogpt/SKILL.md) | Modify or reproduce a minimal GPT training experiment with nanoGPT |
| [sa-build-rwkv](../001-model-architecture/sa-build-rwkv/SKILL.md) | Train, serve, or inspect an RWKV recurrent language-model workflow |
| [sa-pretrain-torchtitan](../001-model-architecture/sa-pretrain-torchtitan/SKILL.md) | Configure or troubleshoot PyTorch-native pretraining using TorchTitan |
| [sa-specify-model-interfaces](../001-model-architecture/sa-specify-model-interfaces/SKILL.md) | Define replaceable model contracts for research comparisons |
| [sa-compare-model-architectures](../001-model-architecture/sa-compare-model-architectures/SKILL.md) | Design a fair architecture comparison |
| [sa-study-graph-predictions](../001-model-architecture/sa-study-graph-predictions/SKILL.md) | evaluate graph neural predictions with PyTorch Geometric under explicit information boundaries |

## 002-tokenization

| Skill | Purpose |
|---|---|
| [sa-train-hf-tokenizer](../002-tokenization/sa-train-hf-tokenizer/SKILL.md) | Train, inspect, or integrate a Hugging Face tokenizer |
| [sa-train-sentencepiece](../002-tokenization/sa-train-sentencepiece/SKILL.md) | Train or validate a SentencePiece vocabulary for raw or multilingual text |
| [sa-audit-tokenization](../002-tokenization/sa-audit-tokenization/SKILL.md) | Measure tokenization quality across languages and input types |
| [sa-migrate-tokenizer-model](../002-tokenization/sa-migrate-tokenizer-model/SKILL.md) | Plan a tokenizer change without silent model incompatibility |

## 003-fine-tuning

| Skill | Purpose |
|---|---|
| [sa-finetune-axolotl](../003-fine-tuning/sa-finetune-axolotl/SKILL.md) | Configure, run, or debug a configuration-driven Axolotl fine-tuning job |
| [sa-finetune-llamafactory](../003-fine-tuning/sa-finetune-llamafactory/SKILL.md) | Prepare or troubleshoot a LLaMA-Factory training and export workflow |
| [sa-adapt-model-peft](../003-fine-tuning/sa-adapt-model-peft/SKILL.md) | Configure and validate parameter-efficient adapters including LoRA or QLoRA |
| [sa-finetune-unsloth](../003-fine-tuning/sa-finetune-unsloth/SKILL.md) | Use Unsloth acceleration for a compatible fine-tuning workload |
| [sa-audit-tuning-data](../003-fine-tuning/sa-audit-tuning-data/SKILL.md) | Validate fine-tuning examples and supervision before training |
| [sa-evaluate-tuning-regressions](../003-fine-tuning/sa-evaluate-tuning-regressions/SKILL.md) | Assess gains and retained capabilities after adaptation |

## 004-mechanistic-interpretability

| Skill | Purpose |
|---|---|
| [sa-trace-model-nnsight](../004-mechanistic-interpretability/sa-trace-model-nnsight/SKILL.md) | Inspect or intervene on activations using NNsight |
| [sa-intervene-pyvene](../004-mechanistic-interpretability/sa-intervene-pyvene/SKILL.md) | Design and execute model-internal interventions with Pyvene |
| [sa-analyze-sparse-features](../004-mechanistic-interpretability/sa-analyze-sparse-features/SKILL.md) | Train or evaluate sparse autoencoders for model activation analysis |
| [sa-inspect-transformerlens](../004-mechanistic-interpretability/sa-inspect-transformerlens/SKILL.md) | Analyze transformer activations and controlled circuit hypotheses with TransformerLens |
| [sa-design-intervention-controls](../004-mechanistic-interpretability/sa-design-intervention-controls/SKILL.md) | Design controls for model-internal causal investigations |
| [sa-validate-feature-interpretations](../004-mechanistic-interpretability/sa-validate-feature-interpretations/SKILL.md) | Test proposed meanings of activations or learned features |

## 005-data-processing

| Skill | Purpose |
|---|---|
| [sa-curate-nemo](../005-data-processing/sa-curate-nemo/SKILL.md) | Build or debug a scalable NeMo Curator data-cleaning pipeline |
| [sa-process-ray-data](../005-data-processing/sa-process-ray-data/SKILL.md) | Scale a data transformation or ingestion pipeline using Ray Data |
| [sa-validate-data-contracts](../005-data-processing/sa-validate-data-contracts/SKILL.md) | Define and check reusable dataset schemas and invariants |
| [sa-audit-splits-leakage](../005-data-processing/sa-audit-splits-leakage/SKILL.md) | Check independence and information flow across research data partitions |

## 006-post-training

| Skill | Purpose |
|---|---|
| [sa-train-grpo](../006-post-training/sa-train-grpo/SKILL.md) | Implement or diagnose group-relative policy optimization |
| [sa-train-miles](../006-post-training/sa-train-miles/SKILL.md) | Configure or debug a Miles distributed reinforcement-learning workflow |
| [sa-train-openrlhf](../006-post-training/sa-train-openrlhf/SKILL.md) | Build or troubleshoot an OpenRLHF preference or online RL pipeline |
| [sa-train-simpo](../006-post-training/sa-train-simpo/SKILL.md) | Run or compare reference-free preference optimization using SimPO |
| [sa-train-slime](../006-post-training/sa-train-slime/SKILL.md) | Configure or debug Slime actor/rollout reinforcement learning |
| [sa-train-torchforge](../006-post-training/sa-train-torchforge/SKILL.md) | Build or troubleshoot a TorchForge agentic RL or supervised training workflow |
| [sa-train-trl](../006-post-training/sa-train-trl/SKILL.md) | Select and configure TRL supervised, preference, or online-RL trainers |
| [sa-train-verl](../006-post-training/sa-train-verl/SKILL.md) | Configure or diagnose a verl distributed reinforcement-learning experiment |
| [sa-audit-reward-functions](../006-post-training/sa-audit-reward-functions/SKILL.md) | Test whether a reward measures the intended outcome |
| [sa-validate-rollout-consistency](../006-post-training/sa-validate-rollout-consistency/SKILL.md) | Check training-policy and rollout agreement in online learning |

## 007-safety-alignment

| Skill | Purpose |
|---|---|
| [sa-design-constitutional-feedback](../007-safety-alignment/sa-design-constitutional-feedback/SKILL.md) | Develop and evaluate a principle-guided critique/revision or AI-feedback workflow |
| [sa-evaluate-llamaguard](../007-safety-alignment/sa-evaluate-llamaguard/SKILL.md) | Integrate or assess a LlamaGuard content-classification model |
| [sa-configure-nemo-rails](../007-safety-alignment/sa-configure-nemo-rails/SKILL.md) | Build or troubleshoot a NeMo Guardrails application policy flow |
| [sa-detect-prompt-injection](../007-safety-alignment/sa-detect-prompt-injection/SKILL.md) | Evaluate or integrate Prompt Guard detection at untrusted-content boundaries |
| [sa-review-research-data-ethics](../007-safety-alignment/sa-review-research-data-ethics/SKILL.md) | Identify applicable data access, consent, and review requirements |
| [sa-red-team-research-tools](../007-safety-alignment/sa-red-team-research-tools/SKILL.md) | Test research agents at instruction, data, and tool boundaries |
| [sa-run-adaptive-ai-risk-studies](../007-safety-alignment/sa-run-adaptive-ai-risk-studies/SKILL.md) | design controlled adaptive AI risk studies with PyRIT |
| [sa-test-predictive-model-security](../007-safety-alignment/sa-test-predictive-model-security/SKILL.md) | test predictive model robustness under explicit adversarial threat models with ART |
| [sa-audit-model-artifact-trust](../007-safety-alignment/sa-audit-model-artifact-trust/SKILL.md) | review and round-trip scikit-learn artifacts with skops |

## 008-distributed-training

| Skill | Purpose |
|---|---|
| [sa-distribute-accelerate](../008-distributed-training/sa-distribute-accelerate/SKILL.md) | Adapt a PyTorch training workflow using Hugging Face Accelerate |
| [sa-scale-deepspeed](../008-distributed-training/sa-scale-deepspeed/SKILL.md) | Configure or troubleshoot DeepSpeed sharding, offload, and training recovery |
| [sa-scale-megatron](../008-distributed-training/sa-scale-megatron/SKILL.md) | Plan or debug Megatron-Core model parallel training |
| [sa-shard-pytorch-fsdp2](../008-distributed-training/sa-shard-pytorch-fsdp2/SKILL.md) | Add or troubleshoot composable FSDP2 sharding in a PyTorch loop |
| [sa-train-lightning](../008-distributed-training/sa-train-lightning/SKILL.md) | Organize or scale a training workflow with PyTorch Lightning |
| [sa-lead-ray-train](../008-distributed-training/sa-lead-ray-train/SKILL.md) | Scale or recover a training job with Ray Train |
| [sa-verify-distributed-equivalence](../008-distributed-training/sa-verify-distributed-equivalence/SKILL.md) | Compare single-worker and distributed training semantics |
| [sa-test-checkpoint-recovery](../008-distributed-training/sa-test-checkpoint-recovery/SKILL.md) | Verify research jobs can restart without silently changing the experiment |

## 009-infrastructure

| Skill | Purpose |
|---|---|
| [sa-provision-lambda](../009-infrastructure/sa-provision-lambda/SKILL.md) | Plan and manage an authorized Lambda GPU workload |
| [sa-execute-modal](../009-infrastructure/sa-execute-modal/SKILL.md) | Package and run an authorized Modal research workload |
| [sa-schedule-skypilot](../009-infrastructure/sa-schedule-skypilot/SKILL.md) | Plan or run a SkyPilot multi-cloud or managed-job workload |
| [sa-plan-compute-budgets](../009-infrastructure/sa-plan-compute-budgets/SKILL.md) | Estimate and enforce research resource limits |
| [sa-package-research-environments](../009-infrastructure/sa-package-research-environments/SKILL.md) | Create a portable and inspectable execution environment |

## 010-optimization

| Skill | Purpose |
|---|---|
| [sa-quantize-awq](../010-optimization/sa-quantize-awq/SKILL.md) | Evaluate activation-aware weight quantization for a supported model/backend |
| [sa-quantize-bitsandbytes](../010-optimization/sa-quantize-bitsandbytes/SKILL.md) | Use bitsandbytes quantized loading, adapters, or optimizer states |
| [sa-optimize-attention](../010-optimization/sa-optimize-attention/SKILL.md) | Select and benchmark a compatible fused or native attention implementation |
| [sa-convert-gguf](../010-optimization/sa-convert-gguf/SKILL.md) | Convert a supported model to GGUF and assess quantization variants |
| [sa-quantize-gptq](../010-optimization/sa-quantize-gptq/SKILL.md) | Run or evaluate GPTQ post-training weight quantization |
| [sa-quantize-hqq](../010-optimization/sa-quantize-hqq/SKILL.md) | Evaluate HQQ quantization and backend-specific execution |
| [sa-diagnose-training](../010-optimization/sa-diagnose-training/SKILL.md) | Diagnose convergence or efficiency problems in an ML training loop |
| [sa-profile-research-workloads](../010-optimization/sa-profile-research-workloads/SKILL.md) | Find measured compute, memory, or I/O bottlenecks |
| [sa-plan-efficient-search](../010-optimization/sa-plan-efficient-search/SKILL.md) | Design a bounded search over research configurations |

## 011-evaluation

| Skill | Purpose |
|---|---|
| [sa-evaluate-code-models](../011-evaluation/sa-evaluate-code-models/SKILL.md) | Evaluate code generation with a compatible BigCode harness |
| [sa-evaluate-lm-harness](../011-evaluation/sa-evaluate-lm-harness/SKILL.md) | Configure or reproduce an LM Evaluation Harness assessment |
| [sa-evaluate-nemo](../011-evaluation/sa-evaluate-nemo/SKILL.md) | Configure or troubleshoot a NeMo Evaluator SDK job |
| [sa-design-evaluation-protocols](../011-evaluation/sa-design-evaluation-protocols/SKILL.md) | Define evaluation that matches a research question and claim |
| [sa-assess-uncertainty-robustness](../011-evaluation/sa-assess-uncertainty-robustness/SKILL.md) | Examine how conclusions depend on sampling and analytic choices |

## 012-inference-serving

| Skill | Purpose |
|---|---|
| [sa-serve-llamacpp](../012-inference-serving/sa-serve-llamacpp/SKILL.md) | Run or benchmark GGUF inference using llama.cpp |
| [sa-serve-sglang](../012-inference-serving/sa-serve-sglang/SKILL.md) | Configure or evaluate SGLang structured or batched inference |
| [sa-serve-tensorrt](../012-inference-serving/sa-serve-tensorrt/SKILL.md) | Build or configure TensorRT-LLM inference for supported NVIDIA hardware |
| [sa-serve-vllm](../012-inference-serving/sa-serve-vllm/SKILL.md) | Configure, debug, or benchmark vLLM offline or API inference |
| [sa-benchmark-inference](../012-inference-serving/sa-benchmark-inference/SKILL.md) | Measure inference quality and performance under realistic workloads |
| [sa-validate-inference-contracts](../012-inference-serving/sa-validate-inference-contracts/SKILL.md) | Check portable behavior across model-serving backends |

## 013-mlops

| Skill | Purpose |
|---|---|
| [sa-track-mlflow](../013-mlops/sa-track-mlflow/SKILL.md) | Log, compare, or package research runs using MLflow |
| [sa-track-swanlab](../013-mlops/sa-track-swanlab/SKILL.md) | Configure SwanLab experiment logging in local, offline, or hosted mode |
| [sa-inspect-tensorboard](../013-mlops/sa-inspect-tensorboard/SKILL.md) | Instrument or diagnose TensorBoard metric and media logging |
| [sa-track-wandb](../013-mlops/sa-track-wandb/SKILL.md) | Configure or audit Weights & Biases experiment tracking |
| [sa-version-research-artifacts](../013-mlops/sa-version-research-artifacts/SKILL.md) | Version code, data, analyses, and outputs with traceable dependencies |
| [sa-export-portable-results](../013-mlops/sa-export-portable-results/SKILL.md) | Package run results independently of a tracking vendor |

## 014-agents

| Skill | Purpose |
|---|---|
| [sa-evolve-agent-policies](../014-agents/sa-evolve-agent-policies/SKILL.md) | Run bounded agent-workspace evolution with A-Evolve |
| [sa-build-autogpt-workflows](../014-agents/sa-build-autogpt-workflows/SKILL.md) | Build or debug an AutoGPT workflow for a bounded task |
| [sa-coordinate-crewai](../014-agents/sa-coordinate-crewai/SKILL.md) | Implement or troubleshoot a CrewAI task workflow |
| [sa-build-langchain-agents](../014-agents/sa-build-langchain-agents/SKILL.md) | Implement or debug a LangChain model/tool workflow |
| [sa-build-llamaindex-research](../014-agents/sa-build-llamaindex-research/SKILL.md) | Build or evaluate a LlamaIndex document-ingestion and query workflow |
| [sa-specify-tool-contracts](../014-agents/sa-specify-tool-contracts/SKILL.md) | Define reliable tool interfaces for research automation |
| [sa-evaluate-research-agents](../014-agents/sa-evaluate-research-agents/SKILL.md) | Assess agents on complete research tasks rather than activity counts |
| [sa-build-typed-research-agents](../014-agents/sa-build-typed-research-agents/SKILL.md) | implement and evaluate typed research agents with Pydantic AI |
| [sa-build-research-tool-servers](../014-agents/sa-build-research-tool-servers/SKILL.md) | expose and verify bounded research operations through the MCP Python SDK |
| [sa-run-durable-research-workflows](../014-agents/sa-run-durable-research-workflows/SKILL.md) | recover long research computations with Temporal workflows and replay |
| [sa-route-model-provider-workloads](../014-agents/sa-route-model-provider-workloads/SKILL.md) | test model routing and provider fallback policies with LiteLLM |

## 015-rag

| Skill | Purpose |
|---|---|
| [sa-index-chroma](../015-rag/sa-index-chroma/SKILL.md) | Build or maintain a Chroma embedding collection |
| [sa-index-faiss](../015-rag/sa-index-faiss/SKILL.md) | Select, build, and assess an exact or approximate FAISS vector index |
| [sa-index-pinecone](../015-rag/sa-index-pinecone/SKILL.md) | Create or maintain an authorized Pinecone vector-search workflow |
| [sa-index-qdrant](../015-rag/sa-index-qdrant/SKILL.md) | Build or evaluate Qdrant dense, sparse, or hybrid retrieval |
| [sa-embed-sentence-transformers](../015-rag/sa-embed-sentence-transformers/SKILL.md) | Generate or train embeddings with Sentence Transformers |
| [sa-build-hybrid-retrieval](../015-rag/sa-build-hybrid-retrieval/SKILL.md) | Combine lexical and semantic retrieval for research sources |
| [sa-verify-retrieved-evidence](../015-rag/sa-verify-retrieved-evidence/SKILL.md) | Check whether retrieved passages support a proposed claim |

## 016-prompt-engineering

| Skill | Purpose |
|---|---|
| [sa-optimize-dspy](../016-prompt-engineering/sa-optimize-dspy/SKILL.md) | Define or optimize DSPy programs under a task-specific evaluation |
| [sa-constrain-guidance](../016-prompt-engineering/sa-constrain-guidance/SKILL.md) | Implement a grammar or structured generation workflow using Guidance |
| [sa-extract-instructor](../016-prompt-engineering/sa-extract-instructor/SKILL.md) | Build typed extraction using Instructor and explicit validation |
| [sa-constrain-outlines](../016-prompt-engineering/sa-constrain-outlines/SKILL.md) | Use Outlines for typed, regex, choice, or grammar-constrained generation |
| [sa-version-research-prompts](../016-prompt-engineering/sa-version-research-prompts/SKILL.md) | Manage prompts as reproducible research inputs |
| [sa-validate-structured-extractions](../016-prompt-engineering/sa-validate-structured-extractions/SKILL.md) | Evaluate structured extraction beyond schema compliance |

## 017-observability

| Skill | Purpose |
|---|---|
| [sa-trace-langsmith](../017-observability/sa-trace-langsmith/SKILL.md) | Instrument and evaluate model/tool traces using LangSmith |
| [sa-trace-phoenix](../017-observability/sa-trace-phoenix/SKILL.md) | Instrument or diagnose a model application using Phoenix/OpenTelemetry |
| [sa-trace-evidence-lineage](../017-observability/sa-trace-evidence-lineage/SKILL.md) | Connect research outputs to the sources and operations that produced them |
| [sa-monitor-research-jobs](../017-observability/sa-monitor-research-jobs/SKILL.md) | Detect stalled, failed, or over-budget research execution |

## 018-multimodal

| Skill | Purpose |
|---|---|
| [sa-generate-audiocraft](../018-multimodal/sa-generate-audiocraft/SKILL.md) | Generate research audio using a compatible AudioCraft model |
| [sa-analyze-blip2](../018-multimodal/sa-analyze-blip2/SKILL.md) | Run or evaluate BLIP-2 captioning or visual question answering |
| [sa-compare-clip](../018-multimodal/sa-compare-clip/SKILL.md) | Use or evaluate CLIP image-text embeddings and zero-shot scoring |
| [sa-evaluate-cosmos](../018-multimodal/sa-evaluate-cosmos/SKILL.md) | Reproduce or assess a Cosmos Policy simulation evaluation |
| [sa-evaluate-llava](../018-multimodal/sa-evaluate-llava/SKILL.md) | Run or assess LLaVA image-conditioned dialogue |
| [sa-adapt-openpi](../018-multimodal/sa-adapt-openpi/SKILL.md) | Prepare, tune, convert, or serve an OpenPI vision-language-action policy |
| [sa-adapt-openvla-oft](../018-multimodal/sa-adapt-openvla-oft/SKILL.md) | Fine-tune or evaluate an OpenVLA-OFT vision-language-action policy |
| [sa-segment-sam](../018-multimodal/sa-segment-sam/SKILL.md) | Generate or evaluate prompt-conditioned masks with Segment Anything |
| [sa-generate-diffusion-assets](../018-multimodal/sa-generate-diffusion-assets/SKILL.md) | Generate or edit synthetic images with a compatible diffusion pipeline |
| [sa-transcribe-whisper](../018-multimodal/sa-transcribe-whisper/SKILL.md) | Transcribe or evaluate speech recognition using Whisper |
| [sa-validate-multimodal-alignment](../018-multimodal/sa-validate-multimodal-alignment/SKILL.md) | Check synchronization and correspondence across research modalities |
| [sa-audit-synthetic-data](../018-multimodal/sa-audit-synthetic-data/SKILL.md) | Evaluate generated data before using it as research evidence or training input |

## 019-emerging-techniques

| Skill | Purpose |
|---|---|
| [sa-distill-models](../019-emerging-techniques/sa-distill-models/SKILL.md) | Train or evaluate a student model using teacher supervision |
| [sa-extend-context](../019-emerging-techniques/sa-extend-context/SKILL.md) | Adapt or assess long-context processing beyond a baseline configuration |
| [sa-merge-models](../019-emerging-techniques/sa-merge-models/SKILL.md) | Combine model checkpoints and evaluate merge tradeoffs |
| [sa-prune-models](../019-emerging-techniques/sa-prune-models/SKILL.md) | Apply and evaluate structured or unstructured model pruning |
| [sa-train-mixture-experts](../019-emerging-techniques/sa-train-mixture-experts/SKILL.md) | Design or diagnose sparse mixture-of-experts training |
| [sa-evaluate-speculative-decoding](../019-emerging-techniques/sa-evaluate-speculative-decoding/SKILL.md) | Implement or benchmark draft-and-verify generation |
| [sa-assess-method-transfer](../019-emerging-techniques/sa-assess-method-transfer/SKILL.md) | Test whether a research technique transfers to new conditions |
| [sa-evaluate-method-compositions](../019-emerging-techniques/sa-evaluate-method-compositions/SKILL.md) | Test interactions between combined research techniques |

## 020-ml-paper-writing

| Skill | Purpose |
|---|---|
| [sa-plot-research-evidence](../020-ml-paper-writing/sa-plot-research-evidence/SKILL.md) | Create accurate, accessible research figures and exact diagrams |
| [sa-write-evidence-manuscripts](../020-ml-paper-writing/sa-write-evidence-manuscripts/SKILL.md) | Draft or revise a research manuscript grounded in supplied evidence |
| [sa-present-research](../020-ml-paper-writing/sa-present-research/SKILL.md) | Turn research evidence into a timed talk, poster narrative, or presentation |
| [sa-write-systems-manuscripts](../020-ml-paper-writing/sa-write-systems-manuscripts/SKILL.md) | Draft or revise a systems paper with defensible design and evaluation |
| [sa-verify-research-citations](../020-ml-paper-writing/sa-verify-research-citations/SKILL.md) | Verify bibliography metadata and whether citations support their attached claims |
| [sa-prepare-research-submissions](../020-ml-paper-writing/sa-prepare-research-submissions/SKILL.md) | Check a manuscript and artifact package against actual venue requirements |

## 021-research-ideation

| Skill | Purpose |
|---|---|
| [sa-form-research-hypotheses](../021-research-ideation/sa-form-research-hypotheses/SKILL.md) | Develop testable research directions from a broad topic or stalled project |
| [sa-reframe-research-problems](../021-research-ideation/sa-reframe-research-problems/SKILL.md) | Generate research alternatives through analogy, inversion, and changed constraints |
| [sa-map-research-literature](../021-research-ideation/sa-map-research-literature/SKILL.md) | Build an inspectable literature landscape for a research question |
| [sa-prioritize-informative-studies](../021-research-ideation/sa-prioritize-informative-studies/SKILL.md) | Choose the next study by decision value and feasibility |

## 022-agent-native-research-artifact

| Skill | Purpose |
|---|---|
| [sa-compile-research-artifacts](../022-agent-native-research-artifact/sa-compile-research-artifacts/SKILL.md) | Convert papers, code, notes, or logs into a source-grounded research artifact |
| [sa-record-research-provenance](../022-agent-native-research-artifact/sa-record-research-provenance/SKILL.md) | Capture decisions, runs, claims, and unresolved work across research sessions |
| [sa-review-research-rigor](../022-agent-native-research-artifact/sa-review-research-rigor/SKILL.md) | Assess whether research claims are supported by their evidence and methods |
| [sa-maintain-claim-evidence-links](../022-agent-native-research-artifact/sa-maintain-claim-evidence-links/SKILL.md) | Maintain explicit support and contradiction records for research claims |
| [sa-assess-evidence-change-impact](../022-agent-native-research-artifact/sa-assess-evidence-change-impact/SKILL.md) | Identify outputs affected by changed data, sources, methods, or assumptions |

## 023-qml-research-design

| Skill | Purpose |
|---|---|
| [sa-qml-lead-discovery](../023-qml-research-design/sa-qml-lead-discovery/SKILL.md) | Coordinate an autonomous, evidence-driven QML investigation from a broad question or existing results |
| [sa-qml-form-mechanistic-hypotheses](../023-qml-research-design/sa-qml-form-mechanistic-hypotheses/SKILL.md) | Turn an observed QML effect or broad topic into falsifiable explanations and informative experiments |
| [sa-qml-lock-study-protocol](../023-qml-research-design/sa-qml-lock-study-protocol/SKILL.md) | Define a prospective, resource-aware protocol for a QML experiment or replication |
| [sa-qml-audit-theory-assumptions](../023-qml-research-design/sa-qml-audit-theory-assumptions/SKILL.md) | Check whether a theoretical QML claim applies to a concrete algorithm and experiment |
| [sa-qml-audit-source-environment](../023-qml-research-design/sa-qml-audit-source-environment/SKILL.md) | Resolve documentation/version conflicts and prepare a reproducible QML execution environment |

## 024-qml-data-encoding

| Skill | Purpose |
|---|---|
| [sa-qml-prepare-classical-data](../024-qml-data-encoding/sa-qml-prepare-classical-data/SKILL.md) | Prepare leakage-safe classical data for a quantum/classical learning comparison |
| [sa-qml-generate-quantum-data](../024-qml-data-encoding/sa-qml-generate-quantum-data/SKILL.md) | Construct reproducible quantum-state, circuit, or process datasets with independently checkable labels |
| [sa-qml-design-data-encodings](../024-qml-data-encoding/sa-qml-design-data-encodings/SKILL.md) | Select and test angle, amplitude, basis, IQP, or re-uploading feature encodings |
| [sa-qml-design-measurements](../024-qml-data-encoding/sa-qml-design-measurements/SKILL.md) | Choose valid readouts and estimate measurement cost for a QML task |
| [sa-qml-quantify-shot-uncertainty](../024-qml-data-encoding/sa-qml-quantify-shot-uncertainty/SKILL.md) | Assess sampling error and allocate measurement repetitions in QML |

## 025-qml-models

| Skill | Purpose |
|---|---|
| [sa-qml-build-variational-models](../025-qml-models/sa-qml-build-variational-models/SKILL.md) | Implement a parameterized circuit classifier or regressor with a defensible baseline |
| [sa-qml-build-quantum-kernels](../025-qml-models/sa-qml-build-quantum-kernels/SKILL.md) | Construct fidelity or projected quantum kernels and evaluate kernel learning |
| [sa-qml-build-hybrid-networks](../025-qml-models/sa-qml-build-hybrid-networks/SKILL.md) | Connect a quantum circuit layer to a classical learning pipeline |
| [sa-qml-learn-quantum-systems](../025-qml-models/sa-qml-learn-quantum-systems/SKILL.md) | Design learning tasks involving quantum-state properties, phases, dynamics, or processes |
| [sa-qml-build-quantum-generators](../025-qml-models/sa-qml-build-quantum-generators/SKILL.md) | Implement and evaluate a quantum Born machine or related generative model |

## 026-qml-optimization-trainability

| Skill | Purpose |
|---|---|
| [sa-qml-verify-quantum-gradients](../026-qml-optimization-trainability/sa-qml-verify-quantum-gradients/SKILL.md) | Select and validate analytic, adjoint, backpropagation, parameter-shift, or stochastic gradients |
| [sa-qml-optimize-quantum-models](../026-qml-optimization-trainability/sa-qml-optimize-quantum-models/SKILL.md) | Select and diagnose optimization of a quantum or hybrid objective |
| [sa-qml-diagnose-trainability](../026-qml-optimization-trainability/sa-qml-diagnose-trainability/SKILL.md) | Investigate vanishing gradients, barren-plateau hypotheses, and optimization failure |
| [sa-qml-study-expressivity](../026-qml-optimization-trainability/sa-qml-study-expressivity/SKILL.md) | Test which target functions or task structures a quantum model can represent and learn |
| [sa-qml-optimize-quantum-geometry](../026-qml-optimization-trainability/sa-qml-optimize-quantum-geometry/SKILL.md) | Evaluate quantum natural-gradient or metric-aware optimization |

## 027-qml-execution

| Skill | Purpose |
|---|---|
| [sa-qml-execute-pennylane](../027-qml-execution/sa-qml-execute-pennylane/SKILL.md) | Build and run verified PennyLane QNodes for a QML investigation |
| [sa-qml-execute-aer](../027-qml-execution/sa-qml-execute-aer/SKILL.md) | Simulate QML circuits with Qiskit Aer and inspect exact/noisy/shot execution |
| [sa-qml-verify-backend-parity](../027-qml-execution/sa-qml-verify-backend-parity/SKILL.md) | Compare circuit behavior across PennyLane, Aer, or an independent reference implementation |
| [sa-qml-compile-profile-circuits](../027-qml-execution/sa-qml-compile-profile-circuits/SKILL.md) | Assess how decomposition, transpilation, batching, and approximation affect QML correctness and cost |
| [sa-qml-design-hardware-protocols](../027-qml-execution/sa-qml-design-hardware-protocols/SKILL.md) | prepare a processor-agnostic hardware experiment protocol using documented circuit and noise models |

## 028-qml-noise-mitigation

| Skill | Purpose |
|---|---|
| [sa-qml-characterize-noise](../028-qml-noise-mitigation/sa-qml-characterize-noise/SKILL.md) | Build and audit noise models relevant to a quantum-learning question |
| [sa-qml-build-mitiq-executors](../028-qml-noise-mitigation/sa-qml-build-mitiq-executors/SKILL.md) | Connect circuit frameworks to Mitiq with correct result types and cost tracking |
| [sa-qml-evaluate-zne](../028-qml-noise-mitigation/sa-qml-evaluate-zne/SKILL.md) | Apply and assess Mitiq zero-noise extrapolation under a fair measurement budget |
| [sa-qml-evaluate-pec](../028-qml-noise-mitigation/sa-qml-evaluate-pec/SKILL.md) | Apply or assess Mitiq probabilistic error cancellation with explicit model and sampling overhead |
| [sa-qml-compare-mitigation-strategies](../028-qml-noise-mitigation/sa-qml-compare-mitigation-strategies/SKILL.md) | Select and evaluate readout mitigation, CDR, twirling, or combined mitigation without selection leakage |

## 029-qml-evaluation-discovery

| Skill | Purpose |
|---|---|
| [sa-qml-benchmark-classical-controls](../029-qml-evaluation-discovery/sa-qml-benchmark-classical-controls/SKILL.md) | Determine whether a QML result survives strong classical and encoding-matched comparisons |
| [sa-qml-design-causal-ablations](../029-qml-evaluation-discovery/sa-qml-design-causal-ablations/SKILL.md) | Test explanations of QML behavior with controlled component changes |
| [sa-qml-confirm-qml-findings](../029-qml-evaluation-discovery/sa-qml-confirm-qml-findings/SKILL.md) | Validate exploratory QML findings on fresh conditions with uncertainty and failure reporting |
| [sa-qml-audit-quantum-advantage](../029-qml-evaluation-discovery/sa-qml-audit-quantum-advantage/SKILL.md) | Evaluate whether a QML advantage claim is justified by its access model and evidence |
| [sa-qml-synthesize-next-discovery](../029-qml-evaluation-discovery/sa-qml-synthesize-next-discovery/SKILL.md) | Turn a sequence of QML results into explanatory findings and the next informative investigation |

## 030-qec-research-design

| Skill | Purpose |
|---|---|
| [sa-qec-lead-discovery](../030-qec-research-design/sa-qec-lead-discovery/SKILL.md) | Carry a broad quantum error correction question through an autonomous bounded scientific cycle |
| [sa-qec-form-mechanistic-hypotheses](../030-qec-research-design/sa-qec-form-mechanistic-hypotheses/SKILL.md) | Turn a QEC observation into falsifiable explanations and efficient discriminating studies |
| [sa-qec-lock-study-protocol](../030-qec-research-design/sa-qec-lock-study-protocol/SKILL.md) | Specify a prospective QEC comparison with valid outcome and stopping definitions |
| [sa-qec-map-literature-assumptions](../030-qec-research-design/sa-qec-map-literature-assumptions/SKILL.md) | Establish what prior QEC results actually assume and where a new study could be informative |
| [sa-qec-audit-source-environment](../030-qec-research-design/sa-qec-audit-source-environment/SKILL.md) | Resolve QEC API/version conflicts and prepare reproducible local execution |

## 031-qec-code-construction

| Skill | Purpose |
|---|---|
| [sa-qec-validate-stabilizer-algebra](../031-qec-code-construction/sa-qec-validate-stabilizer-algebra/SKILL.md) | Verify binary symplectic representations, stabilizers, logical operators, and encoded dimension |
| [sa-qec-construct-css-ldpc](../031-qec-code-construction/sa-qec-construct-css-ldpc/SKILL.md) | Build a CSS or sparse quantum code candidate and assess its actual structural properties |
| [sa-qec-build-topological-experiments](../031-qec-code-construction/sa-qec-build-topological-experiments/SKILL.md) | Construct surface, repetition, or related stabilizer memory circuits with explicit boundaries and observables |
| [sa-qec-analyze-distance-logicals](../031-qec-code-construction/sa-qec-analyze-distance-logicals/SKILL.md) | Determine exact or bounded code/circuit distance and classify harmful residual operators |
| [sa-qec-search-code-structures](../031-qec-code-construction/sa-qec-search-code-structures/SKILL.md) | Search code or schedule candidates under constrained, falsifiable objectives |

## 032-qec-fault-models

| Skill | Purpose |
|---|---|
| [sa-qec-specify-noise-access](../032-qec-fault-models/sa-qec-specify-noise-access/SKILL.md) | Define physically interpretable fault models and fair information access for QEC studies |
| [sa-qec-design-syndrome-extraction](../032-qec-fault-models/sa-qec-design-syndrome-extraction/SKILL.md) | Build and validate repeated syndrome-measurement schedules and detector definitions |
| [sa-qec-audit-detector-error-models](../032-qec-fault-models/sa-qec-audit-detector-error-models/SKILL.md) | Check that a detector error model preserves the relevant circuit fault information |
| [sa-qec-analyze-fault-propagation](../032-qec-fault-models/sa-qec-analyze-fault-propagation/SKILL.md) | Test whether an extraction schedule or logical gadget handles its declared fault set |
| [sa-qec-study-correlations-drift](../032-qec-fault-models/sa-qec-study-correlations-drift/SKILL.md) | Investigate decoder sensitivity to correlations, bias changes, leakage approximations, or calibration drift |

## 033-qec-decoding

| Skill | Purpose |
|---|---|
| [sa-qec-decode-matching](../033-qec-decoding/sa-qec-decode-matching/SKILL.md) | Implement and diagnose PyMatching decoding under its model assumptions |
| [sa-qec-decode-bp-osd](../033-qec-decoding/sa-qec-decode-bp-osd/SKILL.md) | Evaluate BP plus ordered-statistics decoding for a quantum code or compatible detector model |
| [sa-qec-decode-bp-lsd](../033-qec-decoding/sa-qec-decode-bp-lsd/SKILL.md) | Evaluate BP+LSD and localized postprocessing with correct scientific comparisons |
| [sa-qec-learn-decoders](../033-qec-decoding/sa-qec-learn-decoders/SKILL.md) | Design a neural or learned decoder without oracle leakage or unfair baseline comparisons |
| [sa-qec-design-streaming-decoders](../033-qec-decoding/sa-qec-design-streaming-decoders/SKILL.md) | Evaluate online or sliding-window decoding with temporal constraints |
| [sa-qec-diagnose-degeneracy](../033-qec-decoding/sa-qec-diagnose-degeneracy/SKILL.md) | Explain why syndrome-consistent corrections can produce different logical outcomes |

## 034-qec-experiment-execution

| Skill | Purpose |
|---|---|
| [sa-qec-execute-stim](../034-qec-experiment-execution/sa-qec-execute-stim/SKILL.md) | Implement stabilizer-circuit sampling while preserving detector and logical semantics |
| [sa-qec-run-sinter-studies](../034-qec-experiment-execution/sa-qec-run-sinter-studies/SKILL.md) | Collect resumable QEC Monte Carlo results with explicit task identity and sampling semantics |
| [sa-qec-verify-reference-parity](../034-qec-experiment-execution/sa-qec-verify-reference-parity/SKILL.md) | Cross-check matrices, circuits, detector models, and decoder outputs against independent tiny references |
| [sa-qec-estimate-rare-failures](../034-qec-experiment-execution/sa-qec-estimate-rare-failures/SKILL.md) | Plan and interpret low logical-error estimates without false zero-error claims |

## 035-qec-scaling-resources

| Skill | Purpose |
|---|---|
| [sa-qec-estimate-thresholds](../035-qec-scaling-resources/sa-qec-estimate-thresholds/SKILL.md) | Study finite-size crossings and threshold evidence under a declared code/noise/decoder family |
| [sa-qec-analyze-finite-size-scaling](../035-qec-scaling-resources/sa-qec-analyze-finite-size-scaling/SKILL.md) | Check how conclusions depend on code size, rounds, rate, and finite-size corrections |
| [sa-qec-measure-decoder-resources](../035-qec-scaling-resources/sa-qec-measure-decoder-resources/SKILL.md) | Compare QEC decoding quality, latency, throughput, memory, and hardware requirements |
| [sa-qec-analyze-below-threshold-cost](../035-qec-scaling-resources/sa-qec-analyze-below-threshold-cost/SKILL.md) | Estimate resource requirements for a target logical reliability without unsupported extrapolation |

## 036-qec-validation-discovery

| Skill | Purpose |
|---|---|
| [sa-qec-design-causal-ablations](../036-qec-validation-discovery/sa-qec-design-causal-ablations/SKILL.md) | Test why a QEC construction, schedule, or decoder changes performance |
| [sa-qec-confirm-findings](../036-qec-validation-discovery/sa-qec-confirm-findings/SKILL.md) | Test a selected QEC result on fresh data and prespecified conditions |
| [sa-qec-reproduce-qec-results](../036-qec-validation-discovery/sa-qec-reproduce-qec-results/SKILL.md) | Reproduce a published or supplied QEC study and explain deviations |
| [sa-qec-audit-proofs-claims](../036-qec-validation-discovery/sa-qec-audit-proofs-claims/SKILL.md) | Check algebraic, distance, threshold, optimality, or fault-tolerance claims against their actual evidence |
| [sa-qec-synthesize-next-discovery](../036-qec-validation-discovery/sa-qec-synthesize-next-discovery/SKILL.md) | Build explanatory understanding from QEC results and select the next informative investigation |

## 037-qkd-research-design

| Skill | Purpose |
|---|---|
| [sa-qkd-lead-discovery](../037-qkd-research-design/sa-qkd-lead-discovery/SKILL.md) | carry a broad QKD question through a bounded scientific investigation |
| [sa-qkd-form-discriminating-hypotheses](../037-qkd-research-design/sa-qkd-form-discriminating-hypotheses/SKILL.md) | turn a QKD observation into falsifiable explanations and informative comparisons |
| [sa-qkd-lock-study-protocol](../037-qkd-research-design/sa-qkd-lock-study-protocol/SKILL.md) | prespecify a fair QKD comparison with explicit security and resource definitions |
| [sa-qkd-audit-source-environment](../037-qkd-research-design/sa-qkd-audit-source-environment/SKILL.md) | resolve documentation, API, dependency, and backend applicability before QKD execution |
| [sa-qkd-map-literature-claims](../037-qkd-research-design/sa-qkd-map-literature-claims/SKILL.md) | identify informative QKD research gaps without conflating incompatible security results |

## 038-qkd-protocol-channel-models

| Skill | Purpose |
|---|---|
| [sa-qkd-specify-security-model](../038-qkd-protocol-channel-models/sa-qkd-specify-security-model/SKILL.md) | define adversary capabilities and trusted components for a QKD investigation |
| [sa-qkd-model-dv-decoy-protocols](../038-qkd-protocol-channel-models/sa-qkd-model-dv-decoy-protocols/SKILL.md) | construct a discrete-variable QKD model with valid decoy and detection assumptions |
| [sa-qkd-model-cv-protocols](../038-qkd-protocol-channel-models/sa-qkd-model-cv-protocols/SKILL.md) | define a CV-QKD model with explicit normalization and trust conventions |
| [sa-qkd-audit-device-imperfections](../038-qkd-protocol-channel-models/sa-qkd-audit-device-imperfections/SKILL.md) | test how source and detector imperfections change QKD conclusions |
| [sa-qkd-compare-protocol-trust](../038-qkd-protocol-channel-models/sa-qkd-compare-protocol-trust/SKILL.md) | compare prepare-and-measure, entanglement-based, MDI, and DI proposals under aligned assumptions |

## 039-qkd-security-analysis

| Skill | Purpose |
|---|---|
| [sa-qkd-construct-security-proof](../039-qkd-security-analysis/sa-qkd-construct-security-proof/SKILL.md) | connect a QKD implementation to a valid security argument and identify missing obligations |
| [sa-qkd-run-numerical-security](../039-qkd-security-analysis/sa-qkd-run-numerical-security/SKILL.md) | evaluate a protocol with OpenQKDsecurity while preserving bound direction and feasibility |
| [sa-qkd-validate-quantum-constraints](../039-qkd-security-analysis/sa-qkd-validate-quantum-constraints/SKILL.md) | check mathematical validity of states, measurements, covariance matrices, and optimization constraints |
| [sa-qkd-audit-composable-budget](../039-qkd-security-analysis/sa-qkd-audit-composable-budget/SKILL.md) | verify correctness, secrecy, abort, and authentication accounting across QKD blocks |
| [sa-qkd-bound-security-approximations](../039-qkd-security-analysis/sa-qkd-bound-security-approximations/SKILL.md) | measure how truncation, model reduction, and solver errors affect claimed QKD bounds |

## 040-qkd-finite-key-statistics

| Skill | Purpose |
|---|---|
| [sa-qkd-design-parameter-estimation](../040-qkd-finite-key-statistics/sa-qkd-design-parameter-estimation/SKILL.md) | choose sampling and confidence methods that support the intended QKD proof |
| [sa-qkd-estimate-finite-secret-length](../040-qkd-finite-key-statistics/sa-qkd-estimate-finite-secret-length/SKILL.md) | derive an accepted finite-block key length from an applicable entropy bound and public leakage |
| [sa-qkd-infer-decoy-yields](../040-qkd-finite-key-statistics/sa-qkd-infer-decoy-yields/SKILL.md) | bound single-photon yields and errors from finite decoy observations |
| [sa-qkd-optimize-qkd-parameters](../040-qkd-finite-key-statistics/sa-qkd-optimize-qkd-parameters/SKILL.md) | search intensities, basis probabilities, block sizes, or modulation under fixed scientific constraints |
| [sa-qkd-analyze-drift-selection](../040-qkd-finite-key-statistics/sa-qkd-analyze-drift-selection/SKILL.md) | detect calibration drift, nonstationarity, and biased acceptance that alter QKD inference |

## 041-qkd-postprocessing

| Skill | Purpose |
|---|---|
| [sa-qkd-audit-sifting-transcripts](../041-qkd-postprocessing/sa-qkd-audit-sifting-transcripts/SKILL.md) | verify raw-key selection and public information flow through QKD postprocessing |
| [sa-qkd-evaluate-reconciliation](../041-qkd-postprocessing/sa-qkd-evaluate-reconciliation/SKILL.md) | compare Cascade, Winnow, or suitable LDPC reconciliation with leakage and failure accounting |
| [sa-qkd-verify-key-correctness](../041-qkd-postprocessing/sa-qkd-verify-key-correctness/SKILL.md) | design and test key verification with a quantified failure budget |
| [sa-qkd-design-privacy-amplification](../041-qkd-postprocessing/sa-qkd-design-privacy-amplification/SKILL.md) | apply proof-compatible seeded privacy amplification to an established entropy bound |
| [sa-qkd-account-authentication-keys](../041-qkd-postprocessing/sa-qkd-account-authentication-keys/SKILL.md) | model authenticated classical communication and net secret-key consumption |

## 042-qkd-experimental-cv

| Skill | Purpose |
|---|---|
| [sa-qkd-design-cv-experiment](../042-qkd-experimental-cv/sa-qkd-design-cv-experiment/SKILL.md) | translate a CV-QKD question into a calibrated, reproducible experimental plan |
| [sa-qkd-calibrate-shot-noise](../042-qkd-experimental-cv/sa-qkd-calibrate-shot-noise/SKILL.md) | validate CV-QKD normalization and quantify calibration uncertainty |
| [sa-qkd-validate-cv-dsp](../042-qkd-experimental-cv/sa-qkd-validate-cv-dsp/SKILL.md) | test synchronization, phase recovery, and DSP without evaluation leakage |
| [sa-qkd-validate-cv-key-estimation](../042-qkd-experimental-cv/sa-qkd-validate-cv-key-estimation/SKILL.md) | cross-check QOSST or independent CV key-rate calculations against applicable theory |

## 043-qkd-network-systems

| Skill | Purpose |
|---|---|
| [sa-qkd-simulate-physical-networks](../043-qkd-network-systems/sa-qkd-simulate-physical-networks/SKILL.md) | study QKD physical/protocol timing with SeQUeNCe under explicit abstractions |
| [sa-qkd-simulate-qkd-services](../043-qkd-network-systems/sa-qkd-simulate-qkd-services/SKILL.md) | evaluate QKD network service and key management using QKDNetSim |
| [sa-qkd-model-key-routing](../043-qkd-network-systems/sa-qkd-model-key-routing/SKILL.md) | design and test routing, scheduling, and buffer policies with correct key accounting |
| [sa-qkd-measure-qkd-resources](../043-qkd-network-systems/sa-qkd-measure-qkd-resources/SKILL.md) | compare end-to-end QKD yield, latency, computation, and reliability at matched security |

## 044-qkd-validation-discovery

| Skill | Purpose |
|---|---|
| [sa-qkd-verify-independent-references](../044-qkd-validation-discovery/sa-qkd-verify-independent-references/SKILL.md) | cross-check QKD conventions and calculations using exact tiny references |
| [sa-qkd-design-causal-ablations](../044-qkd-validation-discovery/sa-qkd-design-causal-ablations/SKILL.md) | test why a QKD method changes rates, noise, or network behavior |
| [sa-qkd-confirm-qkd-findings](../044-qkd-validation-discovery/sa-qkd-confirm-qkd-findings/SKILL.md) | test a selected QKD result using fresh data and frozen scientific assumptions |
| [sa-qkd-reproduce-qkd-results](../044-qkd-validation-discovery/sa-qkd-reproduce-qkd-results/SKILL.md) | reproduce a QKD study and localize disagreements without hiding changed assumptions |
| [sa-qkd-synthesize-qkd-discovery](../044-qkd-validation-discovery/sa-qkd-synthesize-qkd-discovery/SKILL.md) | turn QKD results into explanatory understanding and the next informative research question |

## 045-qha-research-design

| Skill | Purpose |
|---|---|
| [sa-qha-lead-discovery](../045-qha-research-design/sa-qha-lead-discovery/SKILL.md) | carry a broad quantum-hardware question through a bounded scientific cycle |
| [sa-qha-form-mechanistic-hypotheses](../045-qha-research-design/sa-qha-form-mechanistic-hypotheses/SKILL.md) | turn a device observation into testable physical and numerical explanations |
| [sa-qha-lock-design-study](../045-qha-research-design/sa-qha-lock-design-study/SKILL.md) | prespecify a fair simulation or hardware-design comparison and its claim gate |
| [sa-qha-map-platform-evidence](../045-qha-research-design/sa-qha-map-platform-evidence/SKILL.md) | identify hardware research gaps under comparable physical and fabrication assumptions |
| [sa-qha-audit-tools-conventions](../045-qha-research-design/sa-qha-audit-tools-conventions/SKILL.md) | resolve solver capabilities, source coverage, APIs, units, and data contracts before execution |

## 046-qha-superconducting-circuits

| Skill | Purpose |
|---|---|
| [sa-qha-quantize-superconducting-circuits](../046-qha-superconducting-circuits/sa-qha-quantize-superconducting-circuits/SKILL.md) | construct and validate a Hamiltonian from a superconducting circuit topology |
| [sa-qha-infer-circuit-spectra](../046-qha-superconducting-circuits/sa-qha-infer-circuit-spectra/SKILL.md) | fit superconducting circuit parameters while testing identifiability and model adequacy |
| [sa-qha-engineer-couplers-modes](../046-qha-superconducting-circuits/sa-qha-engineer-couplers-modes/SKILL.md) | study superconducting coupling, avoided crossings, and interaction mechanisms |
| [sa-qha-analyze-loss-noise](../046-qha-superconducting-circuits/sa-qha-analyze-loss-noise/SKILL.md) | connect microscopic or phenomenological noise models to coherence and device tradeoffs |
| [sa-qha-search-circuit-topologies](../046-qha-superconducting-circuits/sa-qha-search-circuit-topologies/SKILL.md) | explore circuit topologies under physical, numerical, and fabrication constraints |

## 047-qha-electromagnetic-analysis

| Skill | Purpose |
|---|---|
| [sa-qha-simulate-electromagnetic-devices](../047-qha-electromagnetic-analysis/sa-qha-simulate-electromagnetic-devices/SKILL.md) | build and audit electromagnetic calculations for quantum-device observables |
| [sa-qha-establish-solver-convergence](../047-qha-electromagnetic-analysis/sa-qha-establish-solver-convergence/SKILL.md) | separate discretization and truncation artifacts from physical hardware effects |
| [sa-qha-audit-boundaries-materials](../047-qha-electromagnetic-analysis/sa-qha-audit-boundaries-materials/SKILL.md) | test whether electromagnetic boundary and material choices preserve the intended device physics |
| [sa-qha-extract-quantum-hamiltonians](../047-qha-electromagnetic-analysis/sa-qha-extract-quantum-hamiltonians/SKILL.md) | convert electromagnetic modes into a validated superconducting Hamiltonian |
| [sa-qha-diagnose-package-crosstalk](../047-qha-electromagnetic-analysis/sa-qha-diagnose-package-crosstalk/SKILL.md) | identify geometry and packaging mechanisms that create unwanted hardware interactions |

## 048-qha-layout-fabrication

| Skill | Purpose |
|---|---|
| [sa-qha-create-parametric-layouts](../048-qha-layout-fabrication/sa-qha-create-parametric-layouts/SKILL.md) | translate a device hypothesis into reproducible parameterized layout geometry |
| [sa-qha-audit-connectivity-design-rules](../048-qha-layout-fabrication/sa-qha-audit-connectivity-design-rules/SKILL.md) | check physical layout intent against ports, nets, geometry, and process constraints |
| [sa-qha-model-process-variation](../048-qha-layout-fabrication/sa-qha-model-process-variation/SKILL.md) | predict process-sensitive device behavior and distinguish robustness from nominal optimization |
| [sa-qha-prepare-fabrication-handoff](../048-qha-layout-fabrication/sa-qha-prepare-fabrication-handoff/SKILL.md) | produce a reviewable fabrication or solver handoff with preserved provenance and assumptions |

## 049-qha-photonic-devices

| Skill | Purpose |
|---|---|
| [sa-qha-simulate-passive-photonics](../049-qha-photonic-devices/sa-qha-simulate-passive-photonics/SKILL.md) | model waveguides, cavities, and couplers with physically validated field calculations |
| [sa-qha-design-photonic-circuits](../049-qha-photonic-devices/sa-qha-design-photonic-circuits/SKILL.md) | compose photonic components into layout and circuit models with consistent interfaces |
| [sa-qha-optimize-photonic-structures](../049-qha-photonic-devices/sa-qha-optimize-photonic-structures/SKILL.md) | search photonic geometries while testing gradient correctness, fabrication limits, and numerical artifacts |
| [sa-qha-model-quantum-optical-interfaces](../049-qha-photonic-devices/sa-qha-model-quantum-optical-interfaces/SKILL.md) | connect optical components to emitter, detector, and quantum-state dynamics |
| [sa-qha-audit-photonic-metrics](../049-qha-photonic-devices/sa-qha-audit-photonic-metrics/SKILL.md) | verify optical and quantum performance claims with consistent normalization and conditioning |

## 050-qha-semiconductor-spin

| Skill | Purpose |
|---|---|
| [sa-qha-solve-semiconductor-confinement](../050-qha-semiconductor-spin/sa-qha-solve-semiconductor-confinement/SKILL.md) | model electrostatics and quantum confinement with validated device assumptions |
| [sa-qha-analyze-charge-transport](../050-qha-semiconductor-spin/sa-qha-analyze-charge-transport/SKILL.md) | study charge stability, tunneling, and many-body effects with a justified transport model |
| [sa-qha-model-spin-valley-structure](../050-qha-semiconductor-spin/sa-qha-model-spin-valley-structure/SKILL.md) | evaluate spin-qubit properties with explicit multiscale and disorder assumptions |
| [sa-qha-map-spin-control-models](../050-qha-semiconductor-spin/sa-qha-map-spin-control-models/SKILL.md) | derive a validated spin-control Hamiltonian from device-level predictions |

## 051-qha-dynamics-control

| Skill | Purpose |
|---|---|
| [sa-qha-construct-open-system-models](../051-qha-dynamics-control/sa-qha-construct-open-system-models/SKILL.md) | build traceable quantum dynamics models for device-level investigations |
| [sa-qha-evaluate-pulses-leakage](../051-qha-dynamics-control/sa-qha-evaluate-pulses-leakage/SKILL.md) | assess hardware control beyond an ideal two-level target |
| [sa-qha-model-readout-measurement](../051-qha-dynamics-control/sa-qha-model-readout-measurement/SKILL.md) | connect resonator or device dynamics to readout observables and backaction |
| [sa-qha-validate-model-reductions](../051-qha-dynamics-control/sa-qha-validate-model-reductions/SKILL.md) | check effective Hamiltonian, mode truncation and surrogate reductions against retained physics |

## 052-qha-optimization-uncertainty

| Skill | Purpose |
|---|---|
| [sa-qha-optimize-hardware-tradeoffs](../052-qha-optimization-uncertainty/sa-qha-optimize-hardware-tradeoffs/SKILL.md) | search device parameters under physical constraints and competing scientific objectives |
| [sa-qha-validate-hardware-gradients](../052-qha-optimization-uncertainty/sa-qha-validate-hardware-gradients/SKILL.md) | check parameter derivatives before using them for hardware optimization or inference |
| [sa-qha-estimate-robust-yield](../052-qha-optimization-uncertainty/sa-qha-estimate-robust-yield/SKILL.md) | quantify design robustness or yield under justified process and operating uncertainty |
| [sa-qha-infer-calibrated-device-models](../052-qha-optimization-uncertainty/sa-qha-infer-calibrated-device-models/SKILL.md) | fit device parameters while accounting for uncertainty and model discrepancy |
| [sa-qha-design-multifidelity-studies](../052-qha-optimization-uncertainty/sa-qha-design-multifidelity-studies/SKILL.md) | combine analytic, reduced, field and experimental models without hiding their discrepancies |

## 053-qha-architecture-codesign

| Skill | Purpose |
|---|---|
| [sa-qha-compare-hardware-architectures](../053-qha-architecture-codesign/sa-qha-compare-hardware-architectures/SKILL.md) | evaluate architecture choices under matched physical tasks and resource constraints |
| [sa-qha-codesign-connectivity-spectra](../053-qha-architecture-codesign/sa-qha-codesign-connectivity-spectra/SKILL.md) | study interaction graphs, frequency allocation and collision/leakage tradeoffs |
| [sa-qha-budget-package-control-resources](../053-qha-architecture-codesign/sa-qha-budget-package-control-resources/SKILL.md) | connect device architecture to physical packaging, wiring, thermal and control constraints |
| [sa-qha-map-device-errors-to-systems](../053-qha-architecture-codesign/sa-qha-map-device-errors-to-systems/SKILL.md) | translate device evidence into justified noise and resource inputs for architecture or QEC analysis |

## 054-qha-validation-discovery

| Skill | Purpose |
|---|---|
| [sa-qha-verify-independent-hardware-references](../054-qha-validation-discovery/sa-qha-verify-independent-hardware-references/SKILL.md) | cross-check device calculations with analytic limits and independent tiny models |
| [sa-qha-design-hardware-ablations](../054-qha-validation-discovery/sa-qha-design-hardware-ablations/SKILL.md) | test why a hardware design or control change improves a scientific outcome |
| [sa-qha-reproduce-hardware-studies](../054-qha-validation-discovery/sa-qha-reproduce-hardware-studies/SKILL.md) | reproduce device or architecture results with traceable model and fabrication assumptions |
| [sa-qha-confirm-hardware-findings](../054-qha-validation-discovery/sa-qha-confirm-hardware-findings/SKILL.md) | test a selected design or mechanism with frozen choices and fresh evidence |
| [sa-qha-synthesize-hardware-discovery](../054-qha-validation-discovery/sa-qha-synthesize-hardware-discovery/SKILL.md) | build explanatory understanding and select the next informative hardware investigation |

## 055-cc-research-design

| Skill | Purpose |
|---|---|
| [sa-cc-lead-discovery](../055-cc-research-design/sa-cc-lead-discovery/SKILL.md) | investigate a computational complexity question through a bounded conjecture, challenge, and confirmation cycle |
| [sa-cc-form-falsifiable-conjectures](../055-cc-research-design/sa-cc-form-falsifiable-conjectures/SKILL.md) | turn an informal performance or hardness question into precise competing statements |
| [sa-cc-audit-theorem-literature](../055-cc-research-design/sa-cc-audit-theorem-literature/SKILL.md) | establish the exact relationship between a proposed complexity result and prior work |
| [sa-cc-lock-research-protocol](../055-cc-research-design/sa-cc-lock-research-protocol/SKILL.md) | make proof search and complexity experiments reproducible without repeated researcher instructions |
| [sa-cc-prioritize-proof-obligations](../055-cc-research-design/sa-cc-prioritize-proof-obligations/SKILL.md) | choose the next lemma, counterexample search, or experiment that most reduces scientific uncertainty |

## 056-cc-cost-models

| Skill | Purpose |
|---|---|
| [sa-cc-specify-computation-model](../056-cc-cost-models/sa-cc-specify-computation-model/SKILL.md) | make the machine semantics and resource measure explicit before deriving a complexity claim |
| [sa-cc-audit-encoding-size](../056-cc-cost-models/sa-cc-audit-encoding-size/SKILL.md) | detect hidden instance expansion and pseudo-polynomial complexity claims |
| [sa-cc-define-resource-semantics](../056-cc-cost-models/sa-cc-define-resource-semantics/SKILL.md) | connect program execution to the exact time, space, or weighted resource being analyzed |
| [sa-cc-formalize-asymptotic-statements](../056-cc-cost-models/sa-cc-formalize-asymptotic-statements/SKILL.md) | express and manipulate complexity bounds with correct domains, limits, and side conditions |
| [sa-cc-transfer-model-bounds](../056-cc-cost-models/sa-cc-transfer-model-bounds/SKILL.md) | justify complexity preservation when changing representations, machines, or program abstractions |

## 057-cc-algorithm-bounds

| Skill | Purpose |
|---|---|
| [sa-cc-derive-loop-bounds](../057-cc-algorithm-bounds/sa-cc-derive-loop-bounds/SKILL.md) | derive a justified runtime bound from loop structure, invariants, and value growth |
| [sa-cc-solve-cost-recurrences](../057-cc-algorithm-bounds/sa-cc-solve-cost-recurrences/SKILL.md) | derive asymptotic bounds from a recurrence justified by algorithm semantics |
| [sa-cc-design-amortized-potentials](../057-cc-algorithm-bounds/sa-cc-design-amortized-potentials/SKILL.md) | explain and prove aggregate operation costs through a potential or accounting invariant |
| [sa-cc-analyze-space-bit-costs](../057-cc-algorithm-bounds/sa-cc-analyze-space-bit-costs/SKILL.md) | derive space or bit-complexity bounds that expose costs hidden by operation counting |
| [sa-cc-refine-verified-algorithms](../057-cc-algorithm-bounds/sa-cc-refine-verified-algorithms/SKILL.md) | preserve functional correctness and resource bounds while refining an abstract algorithm |

## 058-cc-reductions-hardness

| Skill | Purpose |
|---|---|
| [sa-cc-construct-efficient-reductions](../058-cc-reductions-hardness/sa-cc-construct-efficient-reductions/SKILL.md) | prove an efficient reduction with correct direction, encoding, and resource overhead |
| [sa-cc-prove-membership-completeness](../058-cc-reductions-hardness/sa-cc-prove-membership-completeness/SKILL.md) | separate and establish the obligations needed for a complexity-class completeness result |
| [sa-cc-derive-lower-bound-families](../058-cc-reductions-hardness/sa-cc-derive-lower-bound-families/SKILL.md) | construct and validate lower-bound arguments for a precisely stated computation model |
| [sa-cc-audit-conditional-hardness](../058-cc-reductions-hardness/sa-cc-audit-conditional-hardness/SKILL.md) | derive conditional consequences without presenting conjectures as proved separations |
| [sa-cc-compose-reduction-chains](../058-cc-reductions-hardness/sa-cc-compose-reduction-chains/SKILL.md) | prevent semantic and quantitative errors when chaining known complexity results |

## 059-cc-advanced-models

| Skill | Purpose |
|---|---|
| [sa-cc-analyze-parameterized-complexity](../059-cc-advanced-models/sa-cc-analyze-parameterized-complexity/SKILL.md) | study which structural parameters explain tractability and which claims require parameterized reductions |
| [sa-cc-analyze-randomized-costs](../059-cc-advanced-models/sa-cc-analyze-randomized-costs/SKILL.md) | derive probabilistic guarantees with explicit randomness, stopping, and adversarial assumptions |
| [sa-cc-analyze-approximation-costs](../059-cc-advanced-models/sa-cc-analyze-approximation-costs/SKILL.md) | connect accuracy guarantees with encoded input size and computational cost |
| [sa-cc-analyze-parallel-oracle-costs](../059-cc-advanced-models/sa-cc-analyze-parallel-oracle-costs/SKILL.md) | expose work, depth, communication, and oracle costs hidden by a sequential operation count |
| [sa-cc-map-specialized-complexity](../059-cc-advanced-models/sa-cc-map-specialized-complexity/SKILL.md) | scope quantum, query, circuit, communication, or average-case complexity research without inventing source coverage |

## 060-cc-formal-verification

| Skill | Purpose |
|---|---|
| [sa-cc-select-proof-environment](../060-cc-formal-verification/sa-cc-select-proof-environment/SKILL.md) | choose a proof ecosystem based on required theorems, semantics, and reproducible dependencies |
| [sa-cc-prove-lean-cost-bounds](../060-cc-formal-verification/sa-cc-prove-lean-cost-bounds/SKILL.md) | formalize a justified algorithm-cost theorem in Lean using explicit cost functions and mathlib asymptotics |
| [sa-cc-prove-coq-complexity-theorems](../060-cc-formal-verification/sa-cc-prove-coq-complexity-theorems/SKILL.md) | reuse the complexity library definitions to establish computability, reductions, or class results |
| [sa-cc-prove-isabelle-resource-bounds](../060-cc-formal-verification/sa-cc-prove-isabelle-resource-bounds/SKILL.md) | formalize algorithm costs or amortized guarantees with supported Isabelle frameworks |
| [sa-cc-audit-proof-trust](../060-cc-formal-verification/sa-cc-audit-proof-trust/SKILL.md) | check whether a machine-checked result supports the scientific claim being made |

## 061-cc-automated-analysis

| Skill | Purpose |
|---|---|
| [sa-cc-abstract-integer-programs](../061-cc-automated-analysis/sa-cc-abstract-integer-programs/SKILL.md) | construct a sound integer transition model for automated cost analysis |
| [sa-cc-run-koat-analysis](../061-cc-automated-analysis/sa-cc-run-koat-analysis/SKILL.md) | obtain and interpret automated runtime bounds for a supported integer transition system |
| [sa-cc-run-aprove-analysis](../061-cc-automated-analysis/sa-cc-run-aprove-analysis/SKILL.md) | use a verified AProVE configuration to investigate termination or program complexity |
| [sa-cc-diagnose-analysis-failures](../061-cc-automated-analysis/sa-cc-diagnose-analysis-failures/SKILL.md) | turn unknown results or loose bounds into informative semantic or mathematical questions |
| [sa-cc-crosscheck-analysis-results](../061-cc-automated-analysis/sa-cc-crosscheck-analysis-results/SKILL.md) | investigate agreement or disagreement between automatic analyses and independent arguments |

## 062-cc-validation-discovery

| Skill | Purpose |
|---|---|
| [sa-cc-search-counterexample-families](../062-cc-validation-discovery/sa-cc-search-counterexample-families/SKILL.md) | falsify candidate bounds or identify missing hypotheses using adversarial structured instances |
| [sa-cc-design-scaling-experiments](../062-cc-validation-discovery/sa-cc-design-scaling-experiments/SKILL.md) | measure computational scaling without confusing finite runtime observations with asymptotic proofs |
| [sa-cc-reproduce-complexity-results](../062-cc-validation-discovery/sa-cc-reproduce-complexity-results/SKILL.md) | reconstruct a theorem or analyzer result before extending it |
| [sa-cc-confirm-complexity-findings](../062-cc-validation-discovery/sa-cc-confirm-complexity-findings/SKILL.md) | test a promising complexity claim through independent evidence and explicit claim gates |
| [sa-cc-synthesize-next-discovery](../062-cc-validation-discovery/sa-cc-synthesize-next-discovery/SKILL.md) | turn positive, negative, or inconclusive results into an honest research contribution and next study |

## 063-mlt-research-design

| Skill | Purpose |
|---|---|
| [sa-mlt-lead-discovery](../063-mlt-research-design/sa-mlt-lead-discovery/SKILL.md) | carry a broad ML/AI theory question through a bounded conjecture, challenge, proof, and confirmation cycle |
| [sa-mlt-form-theory-conjectures](../063-mlt-research-design/sa-mlt-form-theory-conjectures/SKILL.md) | turn an ML observation into precise competing mathematical conjectures |
| [sa-mlt-audit-theory-literature](../063-mlt-research-design/sa-mlt-audit-theory-literature/SKILL.md) | establish the precise gap between a proposed ML theorem and existing results |
| [sa-mlt-lock-theory-study](../063-mlt-research-design/sa-mlt-lock-theory-study/SKILL.md) | make exploratory theorem search and confirmation reproducible with minimal researcher instructions |
| [sa-mlt-prioritize-theory-obligations](../063-mlt-research-design/sa-mlt-prioritize-theory-obligations/SKILL.md) | choose the next lemma, model, or counterexample search that most reduces uncertainty |

## 064-mlt-mathematical-models

| Skill | Purpose |
|---|---|
| [sa-mlt-specify-learning-model](../064-mlt-mathematical-models/sa-mlt-specify-learning-model/SKILL.md) | define the objects and quantifiers that connect a learning algorithm to its intended theorem |
| [sa-mlt-separate-learning-errors](../064-mlt-mathematical-models/sa-mlt-separate-learning-errors/SKILL.md) | derive a risk decomposition that identifies which mechanism a proposed method changes |
| [sa-mlt-audit-analytic-assumptions](../064-mlt-mathematical-models/sa-mlt-audit-analytic-assumptions/SKILL.md) | verify smoothness convexity coercivity and domain conditions used by a learning-theory argument |
| [sa-mlt-specify-probability-contract](../064-mlt-mathematical-models/sa-mlt-specify-probability-contract/SKILL.md) | make stochastic learning statements valid under explicit measurability integrability and conditioning assumptions |
| [sa-mlt-model-linear-operators](../064-mlt-mathematical-models/sa-mlt-model-linear-operators/SKILL.md) | connect finite-dimensional calculations and operator statements without hidden geometry assumptions |

## 065-mlt-statistical-learning

| Skill | Purpose |
|---|---|
| [sa-mlt-derive-moment-tail-bounds](../065-mlt-statistical-learning/sa-mlt-derive-moment-tail-bounds/SKILL.md) | derive tail controls from supplied moment and expectation foundations |
| [sa-mlt-prove-uniform-generalization](../065-mlt-statistical-learning/sa-mlt-prove-uniform-generalization/SKILL.md) | bound the population risk of a selected predictor through a justified class-wide argument |
| [sa-mlt-analyze-stability-generalization](../065-mlt-statistical-learning/sa-mlt-analyze-stability-generalization/SKILL.md) | connect replace-one sensitivity of a learning algorithm to a valid risk guarantee |
| [sa-mlt-evaluate-finite-posterior-risk](../065-mlt-statistical-learning/sa-mlt-evaluate-finite-posterior-risk/SKILL.md) | calculate exact risks for finite randomized predictors and test sample-dependent selection |
| [sa-mlt-derive-statistical-lower-bounds](../065-mlt-statistical-learning/sa-mlt-derive-statistical-lower-bounds/SKILL.md) | prove a scoped statistical lower bound or no-free-lunch statement for a defined learner class |

## 066-mlt-optimization-theory

| Skill | Purpose |
|---|---|
| [sa-mlt-derive-descent-inequalities](../066-mlt-optimization-theory/sa-mlt-derive-descent-inequalities/SKILL.md) | establish the local inequality that explains an optimization algorithm mechanism |
| [sa-mlt-design-convergence-potentials](../066-mlt-optimization-theory/sa-mlt-design-convergence-potentials/SKILL.md) | find and justify a Lyapunov or estimate-sequence structure for an iterative method |
| [sa-mlt-prove-optimization-rates](../066-mlt-optimization-theory/sa-mlt-prove-optimization-rates/SKILL.md) | turn local inequalities into a justified rate with exact dependence on all relevant parameters |
| [sa-mlt-analyze-proximal-splitting](../066-mlt-optimization-theory/sa-mlt-analyze-proximal-splitting/SKILL.md) | derive convergence guarantees for composite objectives or monotone-operator algorithms |
| [sa-mlt-explain-optimizer-improvements](../066-mlt-optimization-theory/sa-mlt-explain-optimizer-improvements/SKILL.md) | determine whether an apparent rate improvement reflects a new mechanism or a changed comparison |

## 067-mlt-stochastic-dynamics

| Skill | Purpose |
|---|---|
| [sa-mlt-analyze-stochastic-gradients](../067-mlt-stochastic-dynamics/sa-mlt-analyze-stochastic-gradients/SKILL.md) | derive stochastic optimization guarantees under an explicit oracle and sampling model |
| [sa-mlt-prove-martingale-learning-lemmas](../067-mlt-stochastic-dynamics/sa-mlt-prove-martingale-learning-lemmas/SKILL.md) | justify adaptive-learning arguments through filtrations conditional expectations and stopping conditions |
| [sa-mlt-analyze-stochastic-approximation](../067-mlt-stochastic-dynamics/sa-mlt-analyze-stochastic-approximation/SKILL.md) | study limiting behavior of noisy iterative approximation with justified stability conditions |
| [sa-mlt-analyze-markov-dependent-learning](../067-mlt-stochastic-dynamics/sa-mlt-analyze-markov-dependent-learning/SKILL.md) | derive learning guarantees when observations follow a dependent process |
| [sa-mlt-prove-rl-fixed-point-results](../067-mlt-stochastic-dynamics/sa-mlt-prove-rl-fixed-point-results/SKILL.md) | derive Bellman and iteration guarantees under a specified MDP and norm |

## 068-mlt-representation-theory

| Skill | Purpose |
|---|---|
| [sa-mlt-analyze-network-approximation](../068-mlt-representation-theory/sa-mlt-analyze-network-approximation/SKILL.md) | formulate and investigate expressivity or approximation guarantees with correct target norms |
| [sa-mlt-analyze-finite-feature-spaces](../068-mlt-representation-theory/sa-mlt-analyze-finite-feature-spaces/SKILL.md) | analyze finite-dimensional feature matrices projections and quadratic objectives |
| [sa-mlt-analyze-identifiability-symmetries](../068-mlt-representation-theory/sa-mlt-analyze-identifiability-symmetries/SKILL.md) | determine which model properties are identifiable and how symmetries affect theorem statements |
| [sa-mlt-study-implicit-bias](../068-mlt-representation-theory/sa-mlt-study-implicit-bias/SKILL.md) | investigate which solution an optimization procedure selects beyond minimizing its objective |
| [sa-mlt-analyze-finite-probability-models](../068-mlt-representation-theory/sa-mlt-analyze-finite-probability-models/SKILL.md) | derive learning quantities from finite probability tables and explicit kernels |

## 069-mlt-conjectures-counterexamples

| Skill | Purpose |
|---|---|
| [sa-mlt-search-structured-counterexamples](../069-mlt-conjectures-counterexamples/sa-mlt-search-structured-counterexamples/SKILL.md) | challenge a proposed learning theorem with valid adversarial mathematical constructions |
| [sa-mlt-use-smt-for-conjectures](../069-mlt-conjectures-counterexamples/sa-mlt-use-smt-for-conjectures/SKILL.md) | encode supported finite or arithmetic obligations in Z3 and interpret the result correctly |
| [sa-mlt-discover-equational-lemmas](../069-mlt-conjectures-counterexamples/sa-mlt-discover-equational-lemmas/SKILL.md) | use executable algebraic exploration to propose useful intermediate identities |
| [sa-mlt-generalize-proof-patterns](../069-mlt-conjectures-counterexamples/sa-mlt-generalize-proof-patterns/SKILL.md) | turn a special-case proof into a justified reusable mathematical lemma |
| [sa-mlt-test-assumption-necessity](../069-mlt-conjectures-counterexamples/sa-mlt-test-assumption-necessity/SKILL.md) | identify which hypotheses and constants are necessary for a proposed ML theorem |

## 070-mlt-formal-proof-engineering

| Skill | Purpose |
|---|---|
| [sa-mlt-pin-compatible-proof-tools](../070-mlt-formal-proof-engineering/sa-mlt-pin-compatible-proof-tools/SKILL.md) | construct an isolated compatible proof environment from heterogeneous Lean and other assistant references |
| [sa-mlt-decompose-formal-theorems](../070-mlt-formal-proof-engineering/sa-mlt-decompose-formal-theorems/SKILL.md) | translate an informal theorem into a faithful formal statement and manageable proof obligations |
| [sa-mlt-retrieve-and-align-lemmas](../070-mlt-formal-proof-engineering/sa-mlt-retrieve-and-align-lemmas/SKILL.md) | find reusable formal premises and verify their applicability to a learning-theory proof |
| [sa-mlt-search-lean-proofs](../070-mlt-formal-proof-engineering/sa-mlt-search-lean-proofs/SKILL.md) | conduct bounded state-aware proof search through a compatible Lean interface |
| [sa-mlt-trace-proof-dependencies](../070-mlt-formal-proof-engineering/sa-mlt-trace-proof-dependencies/SKILL.md) | extract useful proof structure without confusing source tracing with theorem discovery |

## 071-mlt-computer-assisted-analysis

| Skill | Purpose |
|---|---|
| [sa-mlt-derive-symbolic-theory-identities](../071-mlt-computer-assisted-analysis/sa-mlt-derive-symbolic-theory-identities/SKILL.md) | use SymPy to explore algebra calculus and matrix identities with explicit mathematical assumptions |
| [sa-mlt-explore-performance-estimation](../071-mlt-computer-assisted-analysis/sa-mlt-explore-performance-estimation/SKILL.md) | use PEPit to investigate finite-horizon bounds and worst-case structures under explicit function classes |
| [sa-mlt-reconstruct-optimization-certificates](../071-mlt-computer-assisted-analysis/sa-mlt-reconstruct-optimization-certificates/SKILL.md) | turn numerical dual evidence into a checkable exact optimization argument when possible |
| [sa-mlt-bound-functions-with-enclosures](../071-mlt-computer-assisted-analysis/sa-mlt-bound-functions-with-enclosures/SKILL.md) | use AutoBound to explore valid regional function inequalities with an explicit numerical trust boundary |
| [sa-mlt-validate-differentiable-specifications](../071-mlt-computer-assisted-analysis/sa-mlt-validate-differentiable-specifications/SKILL.md) | connect mathematical derivatives to transformed scientific code without conflating exact and approximate computation |

## 072-mlt-validation-discovery

| Skill | Purpose |
|---|---|
| [sa-mlt-audit-theorem-trust](../072-mlt-validation-discovery/sa-mlt-audit-theorem-trust/SKILL.md) | verify that a formal or computer-assisted result supports the intended ML scientific statement |
| [sa-mlt-reproduce-theory-results](../072-mlt-validation-discovery/sa-mlt-reproduce-theory-results/SKILL.md) | reconstruct a published ML theorem or numerical analysis before extending it |
| [sa-mlt-design-theory-experiments](../072-mlt-validation-discovery/sa-mlt-design-theory-experiments/SKILL.md) | use finite computational experiments to discriminate mathematical mechanisms without claiming universal proof |
| [sa-mlt-confirm-theory-discoveries](../072-mlt-validation-discovery/sa-mlt-confirm-theory-discoveries/SKILL.md) | challenge a selected ML theory result through fresh reasoning and explicit proof-evidence gates |
| [sa-mlt-synthesize-theory-discoveries](../072-mlt-validation-discovery/sa-mlt-synthesize-theory-discoveries/SKILL.md) | turn positive negative and inconclusive mathematical work into a defensible contribution and next question |

## 073-de-research-design

| Skill | Purpose |
|---|---|
| [sa-de-lead-discovery](../073-de-research-design/sa-de-lead-discovery/SKILL.md) | carry a data-engineering research question through a bounded hypothesis, construction, challenge, and confirmation cycle |
| [sa-de-form-data-hypotheses](../073-de-research-design/sa-de-form-data-hypotheses/SKILL.md) | turn a data anomaly or pipeline observation into competing falsifiable explanations |
| [sa-de-specify-data-contracts](../073-de-research-design/sa-de-specify-data-contracts/SKILL.md) | define a dataset in terms that preserve scientific meaning across tools and runs |
| [sa-de-audit-source-coverage](../073-de-research-design/sa-de-audit-source-coverage/SKILL.md) | select data-engineering operations from the supplied source inventory |
| [sa-de-lock-data-study](../073-de-research-design/sa-de-lock-data-study/SKILL.md) | prespecify data and systems comparisons so exploratory choices do not contaminate confirmation |
| [sa-de-select-minimal-data-stack](../073-de-research-design/sa-de-select-minimal-data-stack/SKILL.md) | choose data tools according to semantics scale and operational requirements |

## 074-de-ingestion

| Skill | Purpose |
|---|---|
| [sa-de-profile-source-interfaces](../074-de-ingestion/sa-de-profile-source-interfaces/SKILL.md) | establish reliable source semantics before extracting research data |
| [sa-de-ingest-paginated-apis](../074-de-ingestion/sa-de-ingest-paginated-apis/SKILL.md) | extract API records without silent omissions duplication or unbounded retries |
| [sa-de-design-incremental-loads](../074-de-ingestion/sa-de-design-incremental-loads/SKILL.md) | advance source watermarks only when durable target state supports safe replay |
| [sa-de-extract-consistent-databases](../074-de-ingestion/sa-de-extract-consistent-databases/SKILL.md) | obtain a research extract whose cross-table consistency is justified |
| [sa-de-ingest-files-and-objects](../074-de-ingestion/sa-de-ingest-files-and-objects/SKILL.md) | acquire file datasets with explicit completeness version and storage assumptions |
| [sa-de-reconcile-source-changes](../074-de-ingestion/sa-de-reconcile-source-changes/SKILL.md) | keep research datasets consistent with source updates while preserving historical reproducibility |

## 075-de-schema-semantics

| Skill | Purpose |
|---|---|
| [sa-de-design-identity-and-grain](../075-de-schema-semantics/sa-de-design-identity-and-grain/SKILL.md) | prevent scientific distortion from ambiguous keys or mixed observational units |
| [sa-de-validate-types-and-nulls](../075-de-schema-semantics/sa-de-validate-types-and-nulls/SKILL.md) | preserve the distinction between missing invalid and meaningful values across data systems |
| [sa-de-normalize-time-semantics](../075-de-schema-semantics/sa-de-normalize-time-semantics/SKILL.md) | make event time availability time and time zones explicit in research datasets |
| [sa-de-harmonize-units-and-categories](../075-de-schema-semantics/sa-de-harmonize-units-and-categories/SKILL.md) | combine sources without confusing numerically compatible but semantically different measurements |
| [sa-de-manage-schema-evolution](../075-de-schema-semantics/sa-de-manage-schema-evolution/SKILL.md) | change dataset structure without silently breaking consumers or scientific definitions |
| [sa-de-prevent-research-data-leakage](../075-de-schema-semantics/sa-de-prevent-research-data-leakage/SKILL.md) | construct features cohorts and splits using only information permitted at each research decision |

## 076-de-transformations

| Skill | Purpose |
|---|---|
| [sa-de-build-dataframe-transformations](../076-de-transformations/sa-de-build-dataframe-transformations/SKILL.md) | implement research transformations with explicit invariants and backend behavior |
| [sa-de-audit-join-cardinality](../076-de-transformations/sa-de-audit-join-cardinality/SKILL.md) | prevent unintended multiplication or exclusion of research observations |
| [sa-de-design-sql-analytical-models](../076-de-transformations/sa-de-design-sql-analytical-models/SKILL.md) | build modular analytical tables whose grain lineage and tests preserve the research question |
| [sa-de-validate-sql-dialect-transfers](../076-de-transformations/sa-de-validate-sql-dialect-transfers/SKILL.md) | translate SQL while preserving null time type and aggregation semantics |
| [sa-de-build-incremental-models](../076-de-transformations/sa-de-build-incremental-models/SKILL.md) | maintain derived tables correctly under new late corrected and deleted source records |
| [sa-de-validate-aggregations-and-windows](../076-de-transformations/sa-de-validate-aggregations-and-windows/SKILL.md) | derive aggregates and windowed features with correct denominators boundaries and weighting |

## 077-de-storage-snapshots

| Skill | Purpose |
|---|---|
| [sa-de-design-columnar-layouts](../077-de-storage-snapshots/sa-de-design-columnar-layouts/SKILL.md) | choose file partition and row-group structure using measured workload requirements |
| [sa-de-freeze-research-snapshots](../077-de-storage-snapshots/sa-de-freeze-research-snapshots/SKILL.md) | create identifiable dataset versions that can be replayed without consulting mutable latest state |
| [sa-de-manage-iceberg-tables](../077-de-storage-snapshots/sa-de-manage-iceberg-tables/SKILL.md) | use supported Iceberg catalog and snapshot operations without assuming cross-engine compatibility |
| [sa-de-manage-delta-tables](../077-de-storage-snapshots/sa-de-manage-delta-tables/SKILL.md) | apply supported Delta table operations with explicit version retention and concurrency semantics |
| [sa-de-publish-datasets-atomically](../077-de-storage-snapshots/sa-de-publish-datasets-atomically/SKILL.md) | avoid exposing partial multi-file outputs or advancing state before publication succeeds |
| [sa-de-study-retention-and-replay](../077-de-storage-snapshots/sa-de-study-retention-and-replay/SKILL.md) | preserve the data and metadata needed to reproduce research under evolving storage |

## 078-de-orchestration-recovery

| Skill | Purpose |
|---|---|
| [sa-de-design-recoverable-workflows](../078-de-orchestration-recovery/sa-de-design-recoverable-workflows/SKILL.md) | orchestrate pipeline dependencies with explicit materialization and recovery contracts |
| [sa-de-make-tasks-replay-safe](../078-de-orchestration-recovery/sa-de-make-tasks-replay-safe/SKILL.md) | ensure retries and repeated runs do not duplicate lose or silently change research records |
| [sa-de-plan-partitions-and-backfills](../078-de-orchestration-recovery/sa-de-plan-partitions-and-backfills/SKILL.md) | recompute affected data without corrupting current outputs or leaking future information |
| [sa-de-manage-pipeline-state](../078-de-orchestration-recovery/sa-de-manage-pipeline-state/SKILL.md) | make persistent workflow state auditable recoverable and consistent with durable outputs |
| [sa-de-coordinate-transactions-and-concurrency](../078-de-orchestration-recovery/sa-de-coordinate-transactions-and-concurrency/SKILL.md) | prevent races lost updates and inconsistent publication across pipeline workers |
| [sa-de-recover-failed-data-runs](../078-de-orchestration-recovery/sa-de-recover-failed-data-runs/SKILL.md) | diagnose a failed pipeline and resume without hiding partial or invalid outcomes |

## 079-de-distributed-performance

| Skill | Purpose |
|---|---|
| [sa-de-choose-execution-strategy](../079-de-distributed-performance/sa-de-choose-execution-strategy/SKILL.md) | select an execution model using workload semantics and measured resource limits |
| [sa-de-analyze-query-plans](../079-de-distributed-performance/sa-de-analyze-query-plans/SKILL.md) | identify expensive data operations without changing their scientific semantics |
| [sa-de-control-partitions-and-skew](../079-de-distributed-performance/sa-de-control-partitions-and-skew/SKILL.md) | diagnose uneven work and expensive shuffles with an explicit equivalence check |
| [sa-de-control-memory-and-spill](../079-de-distributed-performance/sa-de-control-memory-and-spill/SKILL.md) | derive and test a resource plan for large data transformations |
| [sa-de-benchmark-data-systems](../079-de-distributed-performance/sa-de-benchmark-data-systems/SKILL.md) | compare data engines or pipeline designs under controlled reproducible conditions |
| [sa-de-study-data-system-scalability](../079-de-distributed-performance/sa-de-study-data-system-scalability/SKILL.md) | identify scaling limits and mechanisms using controlled size and concurrency experiments |

## 080-de-streaming

| Skill | Purpose |
|---|---|
| [sa-de-specify-event-streams](../080-de-streaming/sa-de-specify-event-streams/SKILL.md) | define event identity ordering and update semantics before implementing streaming research pipelines |
| [sa-de-design-event-time-windows](../080-de-streaming/sa-de-design-event-time-windows/SKILL.md) | compute windowed results with explicit lateness and completeness assumptions |
| [sa-de-manage-kafka-offsets](../080-de-streaming/sa-de-manage-kafka-offsets/SKILL.md) | consume events with a source-to-sink checkpoint policy that supports safe replay |
| [sa-de-design-stateful-streaming](../080-de-streaming/sa-de-design-stateful-streaming/SKILL.md) | maintain bounded correct per-key state under event replay and expiration |
| [sa-de-verify-delivery-semantics](../080-de-streaming/sa-de-verify-delivery-semantics/SKILL.md) | determine which exactly-once at-least-once or at-most-once claims the whole pipeline supports |
| [sa-de-reconcile-batch-and-stream](../080-de-streaming/sa-de-reconcile-batch-and-stream/SKILL.md) | compare bounded-reference and streaming outputs under aligned event-time and update semantics |

## 081-de-quality-lineage

| Skill | Purpose |
|---|---|
| [sa-de-design-data-quality-checks](../081-de-quality-lineage/sa-de-design-data-quality-checks/SKILL.md) | translate scientific assumptions into meaningful data validation gates |
| [sa-de-audit-missingness-and-selection](../081-de-quality-lineage/sa-de-audit-missingness-and-selection/SKILL.md) | determine how ingestion validation and filtering change the represented research population |
| [sa-de-detect-data-contract-drift](../081-de-quality-lineage/sa-de-detect-data-contract-drift/SKILL.md) | distinguish source semantic changes from expected variation and pipeline faults |
| [sa-de-record-research-lineage](../081-de-quality-lineage/sa-de-record-research-lineage/SKILL.md) | connect every research dataset and result to actual source transformation and run identities |
| [sa-de-audit-dataset-provenance](../081-de-quality-lineage/sa-de-audit-dataset-provenance/SKILL.md) | establish where research data came from and which versions can actually be reproduced |
| [sa-de-validate-privacy-and-access-boundaries](../081-de-quality-lineage/sa-de-validate-privacy-and-access-boundaries/SKILL.md) | keep research pipelines within authorized source destination and disclosure scope |

## 082-de-validation-discovery

| Skill | Purpose |
|---|---|
| [sa-de-verify-independent-data-references](../082-de-validation-discovery/sa-de-verify-independent-data-references/SKILL.md) | check scientific transformations through a small implementation with different failure modes |
| [sa-de-run-metamorphic-data-tests](../082-de-validation-discovery/sa-de-run-metamorphic-data-tests/SKILL.md) | validate invariants when exact large-output answers are unavailable |
| [sa-de-inject-data-pipeline-failures](../082-de-validation-discovery/sa-de-inject-data-pipeline-failures/SKILL.md) | test recovery and completeness claims through isolated reproducible faults |
| [sa-de-reproduce-data-studies](../082-de-validation-discovery/sa-de-reproduce-data-studies/SKILL.md) | reconstruct a published or prior pipeline result before extending its conclusions |
| [sa-de-confirm-data-discoveries](../082-de-validation-discovery/sa-de-confirm-data-discoveries/SKILL.md) | challenge selected data or systems findings using frozen contracts and fresh evidence |
| [sa-de-synthesize-data-discoveries](../082-de-validation-discovery/sa-de-synthesize-data-discoveries/SKILL.md) | turn successful failed and inconclusive pipeline work into defensible knowledge and next questions |

## 083-ss-research-design

| Skill | Purpose |
|---|---|
| [sa-ss-lead-discovery](../083-ss-research-design/sa-ss-lead-discovery/SKILL.md) | turn a broad social question into a bounded, reproducible cycle of explanation, challenge, and confirmation |
| [sa-ss-form-social-mechanisms](../083-ss-research-design/sa-ss-form-social-mechanisms/SKILL.md) | develop falsifiable explanations of a social pattern |
| [sa-ss-map-constructs-and-estimands](../083-ss-research-design/sa-ss-map-constructs-and-estimands/SKILL.md) | connect theoretical constructs to observable indicators and precise research targets |
| [sa-ss-diagnose-research-designs](../083-ss-research-design/sa-ss-diagnose-research-designs/SKILL.md) | compare study designs before committing research resources |
| [sa-ss-lock-social-study](../083-ss-research-design/sa-ss-lock-social-study/SKILL.md) | register operational definitions and a confirmation plan before examining decisive evidence |
| [sa-ss-audit-social-evidence](../083-ss-research-design/sa-ss-audit-social-evidence/SKILL.md) | select a documented minimal research stack and trace its evidence |

## 084-ss-questionnaire-design

| Skill | Purpose |
|---|---|
| [sa-ss-design-survey-questionnaires](../084-ss-questionnaire-design/sa-ss-design-survey-questionnaires/SKILL.md) | build a complete questionnaire from a research aim with minimal researcher instructions |
| [sa-ss-design-interview-guides](../084-ss-questionnaire-design/sa-ss-design-interview-guides/SKILL.md) | design an open-ended instrument for exploratory and explanatory qualitative research |
| [sa-ss-construct-response-scales](../084-ss-questionnaire-design/sa-ss-construct-response-scales/SKILL.md) | design response options and candidate multi-item scales aligned with constructs |
| [sa-ss-pretest-question-comprehension](../084-ss-questionnaire-design/sa-ss-pretest-question-comprehension/SKILL.md) | use cognitive interviewing to evaluate how respondents interpret survey items |
| [sa-ss-adapt-multilingual-instruments](../084-ss-questionnaire-design/sa-ss-adapt-multilingual-instruments/SKILL.md) | preserve construct meaning across language and cultural contexts |
| [sa-ss-validate-questionnaire-routing](../084-ss-questionnaire-design/sa-ss-validate-questionnaire-routing/SKILL.md) | verify eligibility, skip logic and variable semantics before fielding an instrument |
| [sa-ss-pilot-survey-instruments](../084-ss-questionnaire-design/sa-ss-pilot-survey-instruments/SKILL.md) | evaluate a candidate questionnaire before a main study |
| [sa-ss-design-survey-experiments](../084-ss-questionnaire-design/sa-ss-design-survey-experiments/SKILL.md) | test framing, vignettes and information treatments inside a survey |

## 085-ss-qualitative-mixed-methods

| Skill | Purpose |
|---|---|
| [sa-ss-design-qualitative-sampling](../085-ss-qualitative-mixed-methods/sa-ss-design-qualitative-sampling/SKILL.md) | select information-rich cases for a qualitative research question |
| [sa-ss-develop-qualitative-codebooks](../085-ss-qualitative-mixed-methods/sa-ss-develop-qualitative-codebooks/SKILL.md) | turn qualitative material into a transparent coding procedure |
| [sa-ss-trace-social-processes](../085-ss-qualitative-mixed-methods/sa-ss-trace-social-processes/SKILL.md) | evaluate a proposed social mechanism using temporally ordered case evidence |
| [sa-ss-analyze-deviant-cases](../085-ss-qualitative-mixed-methods/sa-ss-analyze-deviant-cases/SKILL.md) | challenge emerging social explanations with contradictory cases |
| [sa-ss-integrate-mixed-method-evidence](../085-ss-qualitative-mixed-methods/sa-ss-integrate-mixed-method-evidence/SKILL.md) | connect qualitative explanations and quantitative patterns within one study |
| [sa-ss-audit-qualitative-ai-assistance](../085-ss-qualitative-mixed-methods/sa-ss-audit-qualitative-ai-assistance/SKILL.md) | use AI to assist qualitative inquiry while preserving source-grounded interpretation |

## 086-ss-sampling-data

| Skill | Purpose |
|---|---|
| [sa-ss-design-population-samples](../086-ss-sampling-data/sa-ss-design-population-samples/SKILL.md) | connect sample selection to a defined target population |
| [sa-ss-calibrate-survey-weights](../086-ss-sampling-data/sa-ss-calibrate-survey-weights/SKILL.md) | align survey weights with sampling and justified population benchmarks |
| [sa-ss-estimate-survey-populations](../086-ss-sampling-data/sa-ss-estimate-survey-populations/SKILL.md) | produce population and subgroup estimates using the actual survey design |
| [sa-ss-harmonize-social-data](../086-ss-sampling-data/sa-ss-harmonize-social-data/SKILL.md) | assemble comparable social indicators and population data |
| [sa-ss-study-nonresponse-and-attrition](../086-ss-sampling-data/sa-ss-study-nonresponse-and-attrition/SKILL.md) | evaluate how observation selection changes social research conclusions |
| [sa-ss-audit-social-data-provenance](../086-ss-sampling-data/sa-ss-audit-social-data-provenance/SKILL.md) | preserve the meaning and lineage of survey and administrative observations |

## 087-ss-measurement

| Skill | Purpose |
|---|---|
| [sa-ss-evaluate-construct-validity](../087-ss-measurement/sa-ss-evaluate-construct-validity/SKILL.md) | test whether proposed measures represent the intended social construct |
| [sa-ss-analyze-scale-reliability](../087-ss-measurement/sa-ss-analyze-scale-reliability/SKILL.md) | evaluate candidate scales without reducing measurement quality to one coefficient |
| [sa-ss-test-measurement-comparability](../087-ss-measurement/sa-ss-test-measurement-comparability/SKILL.md) | evaluate whether group or time comparisons use comparable measurements |
| [sa-ss-study-item-information](../087-ss-measurement/sa-ss-study-item-information/SKILL.md) | evaluate where a measurement instrument is informative across a latent trait |
| [sa-ss-impute-social-observations](../087-ss-measurement/sa-ss-impute-social-observations/SKILL.md) | design and assess multiple imputation consistent with a social study |
| [sa-ss-compare-operationalizations](../087-ss-measurement/sa-ss-compare-operationalizations/SKILL.md) | test whether a finding survives plausible ways of measuring its constructs |

## 088-ss-causal-policy-evaluation

| Skill | Purpose |
|---|---|
| [sa-ss-identify-causal-effects](../088-ss-causal-policy-evaluation/sa-ss-identify-causal-effects/SKILL.md) | determine which causal question a proposed social study can identify |
| [sa-ss-analyze-randomized-social-studies](../088-ss-causal-policy-evaluation/sa-ss-analyze-randomized-social-studies/SKILL.md) | estimate effects using the actual assignment mechanism |
| [sa-ss-match-and-weight-observational-studies](../088-ss-causal-policy-evaluation/sa-ss-match-and-weight-observational-studies/SKILL.md) | construct comparable observed groups for a declared causal target |
| [sa-ss-evaluate-staggered-policies](../088-ss-causal-policy-evaluation/sa-ss-evaluate-staggered-policies/SKILL.md) | estimate dynamic policy effects with explicit comparison cohorts |
| [sa-ss-evaluate-threshold-policies](../088-ss-causal-policy-evaluation/sa-ss-evaluate-threshold-policies/SKILL.md) | evaluate interventions assigned around eligibility cutoffs |
| [sa-ss-construct-synthetic-policy-controls](../088-ss-causal-policy-evaluation/sa-ss-construct-synthetic-policy-controls/SKILL.md) | study comparative policy effects with explicit panel support |
| [sa-ss-estimate-heterogeneous-policy-effects](../088-ss-causal-policy-evaluation/sa-ss-estimate-heterogeneous-policy-effects/SKILL.md) | investigate whose outcomes change under an intervention using causal machine learning |
| [sa-ss-challenge-causal-assumptions](../088-ss-causal-policy-evaluation/sa-ss-challenge-causal-assumptions/SKILL.md) | test how social causal conclusions depend on unverifiable assumptions |

## 089-ss-statistical-models

| Skill | Purpose |
|---|---|
| [sa-ss-fit-social-outcome-models](../089-ss-statistical-models/sa-ss-fit-social-outcome-models/SKILL.md) | model social outcomes on appropriate scales |
| [sa-ss-model-hierarchical-social-data](../089-ss-statistical-models/sa-ss-model-hierarchical-social-data/SKILL.md) | study individual and contextual variation with multilevel models |
| [sa-ss-model-social-event-histories](../089-ss-statistical-models/sa-ss-model-social-event-histories/SKILL.md) | study time to social events with explicit risk sets |
| [sa-ss-fit-bayesian-social-models](../089-ss-statistical-models/sa-ss-fit-bayesian-social-models/SKILL.md) | express social models with explicit priors and posterior checks |
| [sa-ss-interpret-social-model-contrasts](../089-ss-statistical-models/sa-ss-interpret-social-model-contrasts/SKILL.md) | translate statistical results into population-relevant quantities |
| [sa-ss-compare-social-predictors](../089-ss-statistical-models/sa-ss-compare-social-predictors/SKILL.md) | evaluate predictive models on realistic social deployment targets |

## 090-ss-ai-text-measurement

| Skill | Purpose |
|---|---|
| [sa-ss-define-ai-social-measures](../090-ss-ai-text-measurement/sa-ss-define-ai-social-measures/SKILL.md) | turn an AI coding task into an explicit social measurement study |
| [sa-ss-build-social-text-corpora](../090-ss-ai-text-measurement/sa-ss-build-social-text-corpora/SKILL.md) | construct analyzable corpora with preserved social context |
| [sa-ss-audit-llm-social-annotations](../090-ss-ai-text-measurement/sa-ss-audit-llm-social-annotations/SKILL.md) | validate automated annotations before using them in social conclusions |
| [sa-ss-study-social-topics](../090-ss-ai-text-measurement/sa-ss-study-social-topics/SKILL.md) | discover and challenge themes in social text collections |
| [sa-ss-classify-social-text](../090-ss-ai-text-measurement/sa-ss-classify-social-text/SKILL.md) | evaluate supervised text measures and document scales |
| [sa-ss-test-synthetic-respondent-validity](../090-ss-ai-text-measurement/sa-ss-test-synthetic-respondent-validity/SKILL.md) | evaluate whether simulated respondents support a specific research use |

## 091-ss-spatial-networks

| Skill | Purpose |
|---|---|
| [sa-ss-construct-spatial-social-data](../091-ss-spatial-networks/sa-ss-construct-spatial-social-data/SKILL.md) | align social observations with meaningful geographic units |
| [sa-ss-study-spatial-dependence](../091-ss-spatial-networks/sa-ss-study-spatial-dependence/SKILL.md) | test geographically structured social patterns |
| [sa-ss-model-spatial-social-processes](../091-ss-spatial-networks/sa-ss-model-spatial-social-processes/SKILL.md) | compare models of spatially related social outcomes |
| [sa-ss-construct-social-networks](../091-ss-spatial-networks/sa-ss-construct-social-networks/SKILL.md) | represent social ties without losing their observation process |
| [sa-ss-model-social-tie-formation](../091-ss-spatial-networks/sa-ss-model-social-tie-formation/SKILL.md) | evaluate structural and attribute explanations for network ties |
| [sa-ss-study-temporal-social-networks](../091-ss-spatial-networks/sa-ss-study-temporal-social-networks/SKILL.md) | investigate persistence and change in social ties |

## 092-ss-social-policy-simulation

| Skill | Purpose |
|---|---|
| [sa-ss-design-social-agent-models](../092-ss-social-policy-simulation/sa-ss-design-social-agent-models/SKILL.md) | turn a social explanation into a testable agent-based model |
| [sa-ss-calibrate-social-simulations](../092-ss-social-policy-simulation/sa-ss-calibrate-social-simulations/SKILL.md) | study which social mechanisms remain plausible after empirical calibration |
| [sa-ss-encode-policy-rules](../092-ss-social-policy-simulation/sa-ss-encode-policy-rules/SKILL.md) | represent documented tax-benefit rules with explicit entities and dates |
| [sa-ss-simulate-policy-reforms](../092-ss-social-policy-simulation/sa-ss-simulate-policy-reforms/SKILL.md) | compare baseline and reform scenarios on a shared population |
| [sa-ss-audit-policy-entity-mappings](../092-ss-social-policy-simulation/sa-ss-audit-policy-entity-mappings/SKILL.md) | verify household and tax-unit identities in policy analysis |
| [sa-ss-study-distributional-policy-scenarios](../092-ss-social-policy-simulation/sa-ss-study-distributional-policy-scenarios/SKILL.md) | compare who gains and loses under explicit policy scenarios |

## 093-ss-evidence-synthesis

| Skill | Purpose |
|---|---|
| [sa-ss-synthesize-social-study-effects](../093-ss-evidence-synthesis/sa-ss-synthesize-social-study-effects/SKILL.md) | combine comparable study estimates while preserving their scientific targets |
| [sa-ss-audit-evidence-selection](../093-ss-evidence-synthesis/sa-ss-audit-evidence-selection/SKILL.md) | evaluate how study and outcome selection affect a social evidence base |
| [sa-ss-study-social-effect-transport](../093-ss-evidence-synthesis/sa-ss-study-social-effect-transport/SKILL.md) | assess whether social findings can inform a new target setting |
| [sa-ss-integrate-policy-evidence](../093-ss-evidence-synthesis/sa-ss-integrate-policy-evidence/SKILL.md) | connect empirical findings and policy scenarios to a transparent decision |
| [sa-ss-design-social-replications](../093-ss-evidence-synthesis/sa-ss-design-social-replications/SKILL.md) | choose replications that distinguish chance, measurement and context explanations |
| [sa-ss-write-social-discovery-dossiers](../093-ss-evidence-synthesis/sa-ss-write-social-discovery-dossiers/SKILL.md) | synthesize a social research program into testable scientific claims |

## 094-ss-validation-discovery

| Skill | Purpose |
|---|---|
| [sa-ss-verify-social-reference-cases](../094-ss-validation-discovery/sa-ss-verify-social-reference-cases/SKILL.md) | check numerical and logical analyses against independent small references |
| [sa-ss-audit-social-leakage](../094-ss-validation-discovery/sa-ss-audit-social-leakage/SKILL.md) | prevent shared-source and future-information leakage in AI social research |
| [sa-ss-challenge-social-findings](../094-ss-validation-discovery/sa-ss-challenge-social-findings/SKILL.md) | design targeted attempts to refute a social explanation |
| [sa-ss-confirm-social-discoveries](../094-ss-validation-discovery/sa-ss-confirm-social-discoveries/SKILL.md) | evaluate a selected discovery using protected independent evidence |
| [sa-ss-reproduce-social-research](../094-ss-validation-discovery/sa-ss-reproduce-social-research/SKILL.md) | make social research computationally and evidentially replayable |
| [sa-ss-prioritize-social-discovery-experiments](../094-ss-validation-discovery/sa-ss-prioritize-social-discovery-experiments/SKILL.md) | choose follow-up research that can resolve competing social explanations |

## 095-dgv-research-design

| Skill | Purpose |
|---|---|
| [sa-dgv-lead-discovery](../095-dgv-research-design/sa-dgv-lead-discovery/SKILL.md) | investigate a broad data question through a bounded generation, challenge and confirmation cycle |
| [sa-dgv-form-data-hypotheses](../095-dgv-research-design/sa-dgv-form-data-hypotheses/SKILL.md) | derive testable hypotheses about how data generation changes scientific conclusions |
| [sa-dgv-specify-data-use-contracts](../095-dgv-research-design/sa-dgv-specify-data-use-contracts/SKILL.md) | define what generated or transformed data must mean and support |
| [sa-dgv-design-generation-benchmarks](../095-dgv-research-design/sa-dgv-design-generation-benchmarks/SKILL.md) | compare generators without favorable evaluation selection |
| [sa-dgv-audit-documented-data-operations](../095-dgv-research-design/sa-dgv-audit-documented-data-operations/SKILL.md) | select task-supported tools from the supplied source collections |
| [sa-dgv-freeze-data-study](../095-dgv-research-design/sa-dgv-freeze-data-study/SKILL.md) | protect confirmation integrity in iterative data research |

## 096-dgv-data-formatting

| Skill | Purpose |
|---|---|
| [sa-dgv-format-tabular-research-data](../096-dgv-data-formatting/sa-dgv-format-tabular-research-data/SKILL.md) | convert raw tables into an analysis-ready representation while preserving meaning |
| [sa-dgv-format-text-research-data](../096-dgv-data-formatting/sa-dgv-format-text-research-data/SKILL.md) | structure text corpora without losing content, context or annotation alignment |
| [sa-dgv-design-tabular-schemas](../096-dgv-data-formatting/sa-dgv-design-tabular-schemas/SKILL.md) | make table types and scientific semantics explicit |
| [sa-dgv-format-structured-text-records](../096-dgv-data-formatting/sa-dgv-format-structured-text-records/SKILL.md) | define and validate structured records from text and LLM output |
| [sa-dgv-format-sequences-and-panels](../096-dgv-data-formatting/sa-dgv-format-sequences-and-panels/SKILL.md) | preserve entity and time semantics when formatting repeated observations |
| [sa-dgv-format-relational-data](../096-dgv-data-formatting/sa-dgv-format-relational-data/SKILL.md) | preserve keys, entities and cardinality across linked datasets |
| [sa-dgv-verify-data-interchange](../096-dgv-data-formatting/sa-dgv-verify-data-interchange/SKILL.md) | test whether serialization preserves the research data contract |
| [sa-dgv-format-training-and-evaluation-data](../096-dgv-data-formatting/sa-dgv-format-training-and-evaluation-data/SKILL.md) | prepare task-specific text and table records with protected evaluation identities |

## 097-dgv-feature-engineering

| Skill | Purpose |
|---|---|
| [sa-dgv-design-scientific-features](../097-dgv-feature-engineering/sa-dgv-design-scientific-features/SKILL.md) | create features tied to hypotheses, measurement and decision timing |
| [sa-dgv-engineer-tabular-features](../097-dgv-feature-engineering/sa-dgv-engineer-tabular-features/SKILL.md) | construct robust numerical and categorical features |
| [sa-dgv-engineer-text-features](../097-dgv-feature-engineering/sa-dgv-engineer-text-features/SKILL.md) | construct interpretable text representations aligned with a research target |
| [sa-dgv-engineer-semantic-representations](../097-dgv-feature-engineering/sa-dgv-engineer-semantic-representations/SKILL.md) | use semantic representations as testable research measurements |
| [sa-dgv-engineer-temporal-and-relational-features](../097-dgv-feature-engineering/sa-dgv-engineer-temporal-and-relational-features/SKILL.md) | construct as-known-at-time aggregations and linked features |
| [sa-dgv-fit-features-without-leakage](../097-dgv-feature-engineering/sa-dgv-fit-features-without-leakage/SKILL.md) | prevent evaluation information from entering learned features |
| [sa-dgv-select-and-ablate-features](../097-dgv-feature-engineering/sa-dgv-select-and-ablate-features/SKILL.md) | evaluate which feature families add reproducible information |
| [sa-dgv-validate-feature-stability](../097-dgv-feature-engineering/sa-dgv-validate-feature-stability/SKILL.md) | test whether engineered features retain their meaning under change |

## 098-dgv-controlled-simulation

| Skill | Purpose |
|---|---|
| [sa-dgv-design-data-generating-processes](../098-dgv-controlled-simulation/sa-dgv-design-data-generating-processes/SKILL.md) | encode scientific assumptions in transparent simulated datasets |
| [sa-dgv-simulate-dependence-and-clusters](../098-dgv-controlled-simulation/sa-dgv-simulate-dependence-and-clusters/SKILL.md) | study how dependence changes statistical and predictive results |
| [sa-dgv-simulate-missingness-and-label-noise](../098-dgv-controlled-simulation/sa-dgv-simulate-missingness-and-label-noise/SKILL.md) | challenge methods with controlled observation and annotation errors |
| [sa-dgv-generate-scientific-test-fixtures](../098-dgv-controlled-simulation/sa-dgv-generate-scientific-test-fixtures/SKILL.md) | construct small data examples that exercise scientific edge cases |
| [sa-dgv-study-simulation-error](../098-dgv-controlled-simulation/sa-dgv-study-simulation-error/SKILL.md) | separate simulation variability from method differences |
| [sa-dgv-construct-adversarial-data-cases](../098-dgv-controlled-simulation/sa-dgv-construct-adversarial-data-cases/SKILL.md) | find small datasets that distinguish competing verification or analysis claims |

## 099-dgv-tabular-generation

| Skill | Purpose |
|---|---|
| [sa-dgv-fit-tabular-generators](../099-dgv-tabular-generation/sa-dgv-fit-tabular-generators/SKILL.md) | learn synthetic tables under an explicit scientific-use contract |
| [sa-dgv-generate-constrained-tables](../099-dgv-tabular-generation/sa-dgv-generate-constrained-tables/SKILL.md) | produce synthetic tables with explicit scientific constraints |
| [sa-dgv-generate-relational-datasets](../099-dgv-tabular-generation/sa-dgv-generate-relational-datasets/SKILL.md) | preserve relational structure in synthetic multi-table datasets |
| [sa-dgv-generate-sequential-datasets](../099-dgv-tabular-generation/sa-dgv-generate-sequential-datasets/SKILL.md) | synthesize sequences while preserving declared temporal structure |
| [sa-dgv-synthesize-statistical-microdata](../099-dgv-tabular-generation/sa-dgv-synthesize-statistical-microdata/SKILL.md) | create synthetic microdata with explicit analysis and disclosure targets |
| [sa-dgv-study-synthetic-augmentation](../099-dgv-tabular-generation/sa-dgv-study-synthetic-augmentation/SKILL.md) | test whether synthetic augmentation improves learning on real target populations |

## 100-dgv-text-generation

| Skill | Purpose |
|---|---|
| [sa-dgv-design-text-generation-studies](../100-dgv-text-generation/sa-dgv-design-text-generation-studies/SKILL.md) | generate text datasets from an explicit task and coverage specification |
| [sa-dgv-generate-source-grounded-text](../100-dgv-text-generation/sa-dgv-generate-source-grounded-text/SKILL.md) | derive text examples whose claims can be traced to source material |
| [sa-dgv-generate-dialogues-and-preferences](../100-dgv-text-generation/sa-dgv-generate-dialogues-and-preferences/SKILL.md) | construct dialogue and preference examples with explicit quality criteria |
| [sa-dgv-generate-mixed-structured-records](../100-dgv-text-generation/sa-dgv-generate-mixed-structured-records/SKILL.md) | combine sampled fields and generated text under a coherent record schema |
| [sa-dgv-generate-multilingual-text](../100-dgv-text-generation/sa-dgv-generate-multilingual-text/SKILL.md) | create multilingual data while evaluating language-specific meaning and coverage |
| [sa-dgv-control-generation-diversity](../100-dgv-text-generation/sa-dgv-control-generation-diversity/SKILL.md) | study how prompts, sampling and filters shape generated text distributions |

## 101-dgv-structural-verification

| Skill | Purpose |
|---|---|
| [sa-dgv-verify-data-contracts](../101-dgv-structural-verification/sa-dgv-verify-data-contracts/SKILL.md) | turn scientific data requirements into auditable checks |
| [sa-dgv-verify-cross-field-consistency](../101-dgv-structural-verification/sa-dgv-verify-cross-field-consistency/SKILL.md) | check that linked values and records obey declared domain relationships |
| [sa-dgv-test-data-transformation-properties](../101-dgv-structural-verification/sa-dgv-test-data-transformation-properties/SKILL.md) | challenge transformations with generated valid and boundary inputs |
| [sa-dgv-verify-data-repairs](../101-dgv-structural-verification/sa-dgv-verify-data-repairs/SKILL.md) | repair data defects without hiding changes to the scientific sample |
| [sa-dgv-verify-generated-factual-support](../101-dgv-structural-verification/sa-dgv-verify-generated-factual-support/SKILL.md) | evaluate factual claims separately from fluent or schema-valid text |
| [sa-dgv-verify-record-and-split-identities](../101-dgv-structural-verification/sa-dgv-verify-record-and-split-identities/SKILL.md) | detect duplicate identities and protected-partition overlap |

## 102-dgv-curation-annotation

| Skill | Purpose |
|---|---|
| [sa-dgv-deduplicate-research-corpora](../102-dgv-curation-annotation/sa-dgv-deduplicate-research-corpora/SKILL.md) | remove redundant text with explicit scientific sampling consequences |
| [sa-dgv-curate-text-quality](../102-dgv-curation-annotation/sa-dgv-curate-text-quality/SKILL.md) | filter text corpora while preserving task-relevant diversity |
| [sa-dgv-audit-label-quality](../102-dgv-curation-annotation/sa-dgv-audit-label-quality/SKILL.md) | prioritize suspected label errors using independent predictive evidence |
| [sa-dgv-design-human-data-review](../102-dgv-curation-annotation/sa-dgv-design-human-data-review/SKILL.md) | construct a review process that evaluates generated data independently |
| [sa-dgv-audit-data-selection-effects](../102-dgv-curation-annotation/sa-dgv-audit-data-selection-effects/SKILL.md) | measure how curation changes populations and scientific relationships |
| [sa-dgv-record-generation-and-curation-lineage](../102-dgv-curation-annotation/sa-dgv-record-generation-and-curation-lineage/SKILL.md) | make generated and curated datasets auditable and replayable |

## 103-dgv-quality-utility

| Skill | Purpose |
|---|---|
| [sa-dgv-measure-tabular-fidelity](../103-dgv-quality-utility/sa-dgv-measure-tabular-fidelity/SKILL.md) | compare synthetic and real distributions at scientifically relevant levels |
| [sa-dgv-evaluate-real-data-utility](../103-dgv-quality-utility/sa-dgv-evaluate-real-data-utility/SKILL.md) | test whether synthetic data supports a specified real-data task |
| [sa-dgv-measure-text-diversity-and-coverage](../103-dgv-quality-utility/sa-dgv-measure-text-diversity-and-coverage/SKILL.md) | evaluate whether generated text covers the intended task distribution |
| [sa-dgv-evaluate-subgroup-data-quality](../103-dgv-quality-utility/sa-dgv-evaluate-subgroup-data-quality/SKILL.md) | test whether aggregate quality hides harmful or scientifically important subgroup errors |
| [sa-dgv-study-data-drift](../103-dgv-quality-utility/sa-dgv-study-data-drift/SKILL.md) | detect and explain changes between data populations or releases |
| [sa-dgv-study-quality-tradeoffs](../103-dgv-quality-utility/sa-dgv-study-quality-tradeoffs/SKILL.md) | compare data-generation choices across distinct scientific objectives |

## 104-dgv-privacy

| Skill | Purpose |
|---|---|
| [sa-dgv-define-disclosure-threat-models](../104-dgv-privacy/sa-dgv-define-disclosure-threat-models/SKILL.md) | specify what information a synthetic-data adversary could recover |
| [sa-dgv-audit-synthetic-disclosure](../104-dgv-privacy/sa-dgv-audit-synthetic-disclosure/SKILL.md) | evaluate synthetic-data disclosure using explicit attacks and controls |
| [sa-dgv-detect-and-transform-personal-data](../104-dgv-privacy/sa-dgv-detect-and-transform-personal-data/SKILL.md) | inspect and transform sensitive text and structured fields |
| [sa-dgv-design-private-generation-training](../104-dgv-privacy/sa-dgv-design-private-generation-training/SKILL.md) | train supported generative models under a declared differential-privacy accounting model |
| [sa-dgv-analyze-private-statistics](../104-dgv-privacy/sa-dgv-analyze-private-statistics/SKILL.md) | compute statistics and models with explicit privacy parameters |
| [sa-dgv-verify-privacy-accounting-scope](../104-dgv-privacy/sa-dgv-verify-privacy-accounting-scope/SKILL.md) | audit whether a privacy claim covers the actual data workflow |

## 105-dgv-analysis

| Skill | Purpose |
|---|---|
| [sa-dgv-analyze-tabular-relationships](../105-dgv-analysis/sa-dgv-analyze-tabular-relationships/SKILL.md) | estimate statistical relationships with explicit population and uncertainty |
| [sa-dgv-analyze-text-patterns](../105-dgv-analysis/sa-dgv-analyze-text-patterns/SKILL.md) | study text patterns while preserving sources and denominators |
| [sa-dgv-analyze-semantic-structure](../105-dgv-analysis/sa-dgv-analyze-semantic-structure/SKILL.md) | discover and challenge semantic structure in text datasets |
| [sa-dgv-build-data-task-baselines](../105-dgv-analysis/sa-dgv-build-data-task-baselines/SKILL.md) | measure predictive information in text and tabular datasets fairly |
| [sa-dgv-calibrate-analysis-metrics](../105-dgv-analysis/sa-dgv-calibrate-analysis-metrics/SKILL.md) | verify that evaluation scores measure the intended research target |
| [sa-dgv-interpret-data-analysis-findings](../105-dgv-analysis/sa-dgv-interpret-data-analysis-findings/SKILL.md) | explain which scientific conclusions a data study supports |

## 106-dgv-validation-discovery

| Skill | Purpose |
|---|---|
| [sa-dgv-verify-independent-data-references](../106-dgv-validation-discovery/sa-dgv-verify-independent-data-references/SKILL.md) | check data results against transparent independent calculations |
| [sa-dgv-run-metamorphic-data-studies](../106-dgv-validation-discovery/sa-dgv-run-metamorphic-data-studies/SKILL.md) | test intended invariances when complete ground truth is unavailable |
| [sa-dgv-challenge-data-findings](../106-dgv-validation-discovery/sa-dgv-challenge-data-findings/SKILL.md) | design targeted attempts to refute a preferred generation or analysis conclusion |
| [sa-dgv-confirm-data-discoveries](../106-dgv-validation-discovery/sa-dgv-confirm-data-discoveries/SKILL.md) | confirm a selected data finding under frozen generation and analysis choices |
| [sa-dgv-reproduce-data-studies](../106-dgv-validation-discovery/sa-dgv-reproduce-data-studies/SKILL.md) | replay a data study from preserved sources and explicit computational identities |
| [sa-dgv-prioritize-next-data-experiments](../106-dgv-validation-discovery/sa-dgv-prioritize-next-data-experiments/SKILL.md) | choose follow-up studies that resolve scientific uncertainty efficiently |

## 107-econ-research-design

| Skill | Purpose |
|---|---|
| [sa-econ-lead-discovery](../107-econ-research-design/sa-econ-lead-discovery/SKILL.md) | investigate a broad economic question through a bounded scientific cycle |
| [sa-econ-generate-research-ideas](../107-econ-research-design/sa-econ-generate-research-ideas/SKILL.md) | develop original and testable economics questions with social value |
| [sa-econ-build-economic-mechanisms](../107-econ-research-design/sa-econ-build-economic-mechanisms/SKILL.md) | turn economic intuition into falsifiable mechanisms |
| [sa-econ-design-identification](../107-econ-research-design/sa-econ-design-identification/SKILL.md) | choose credible variation for an economic estimand |
| [sa-econ-design-economic-studies](../107-econ-research-design/sa-econ-design-economic-studies/SKILL.md) | freeze a feasible economic research protocol |
| [sa-econ-map-economic-evidence](../107-econ-research-design/sa-econ-map-economic-evidence/SKILL.md) | synthesize economic evidence into a decision-relevant research gap |

## 108-econ-data-measurement

| Skill | Purpose |
|---|---|
| [sa-econ-acquire-economic-data](../108-econ-data-measurement/sa-econ-acquire-economic-data/SKILL.md) | retrieve economic series with reproducible metadata |
| [sa-econ-construct-real-time-vintages](../108-econ-data-measurement/sa-econ-construct-real-time-vintages/SKILL.md) | reconstruct information available at an economic decision date |
| [sa-econ-harmonize-prices-and-units](../108-econ-data-measurement/sa-econ-harmonize-prices-and-units/SKILL.md) | make economic quantities comparable without changing their meaning |
| [sa-econ-build-economic-panels](../108-econ-data-measurement/sa-econ-build-economic-panels/SKILL.md) | construct panels with transparent cohort and timing semantics |
| [sa-econ-analyze-economic-surveys](../108-econ-data-measurement/sa-econ-analyze-economic-surveys/SKILL.md) | estimate population economic quantities using survey design |
| [sa-econ-engineer-economic-measures](../108-econ-data-measurement/sa-econ-engineer-economic-measures/SKILL.md) | construct economic features and text measurements without timing leakage |

## 109-econ-econometrics

| Skill | Purpose |
|---|---|
| [sa-econ-estimate-economic-regressions](../109-econ-econometrics/sa-econ-estimate-economic-regressions/SKILL.md) | estimate economic associations with justified specifications |
| [sa-econ-estimate-panel-models](../109-econ-econometrics/sa-econ-estimate-panel-models/SKILL.md) | separate within-unit variation from between-unit comparisons |
| [sa-econ-estimate-instrumental-variables](../109-econ-econometrics/sa-econ-estimate-instrumental-variables/SKILL.md) | estimate an IV estimand with credible instruments and weak-identification checks |
| [sa-econ-design-economic-inference](../109-econ-econometrics/sa-econ-design-economic-inference/SKILL.md) | align economic uncertainty with sampling and assignment |
| [sa-econ-interpret-economic-effects](../109-econ-econometrics/sa-econ-interpret-economic-effects/SKILL.md) | translate fitted models into meaningful economic contrasts |
| [sa-econ-diagnose-economic-specifications](../109-econ-econometrics/sa-econ-diagnose-economic-specifications/SKILL.md) | distinguish specification failure from substantive economic mechanisms |

## 110-econ-causal-policy-evaluation

| Skill | Purpose |
|---|---|
| [sa-econ-evaluate-staggered-policies](../110-econ-causal-policy-evaluation/sa-econ-evaluate-staggered-policies/SKILL.md) | estimate cohort-time effects under credible comparison groups |
| [sa-econ-evaluate-cutoff-policies](../110-econ-causal-policy-evaluation/sa-econ-evaluate-cutoff-policies/SKILL.md) | estimate local policy effects at eligibility thresholds |
| [sa-econ-design-cutoff-study-power](../110-econ-causal-policy-evaluation/sa-econ-design-cutoff-study-power/SKILL.md) | plan RD studies and multiple-cutoff comparisons |
| [sa-econ-estimate-synthetic-policy-controls](../110-econ-causal-policy-evaluation/sa-econ-estimate-synthetic-policy-controls/SKILL.md) | evaluate aggregate interventions with credible donor comparisons |
| [sa-econ-estimate-heterogeneous-effects](../110-econ-causal-policy-evaluation/sa-econ-estimate-heterogeneous-effects/SKILL.md) | study treatment-effect variation without overfitting policy groups |
| [sa-econ-analyze-causal-sensitivity](../110-econ-causal-policy-evaluation/sa-econ-analyze-causal-sensitivity/SKILL.md) | quantify how identifying-assumption violations change conclusions |
| [sa-econ-evaluate-randomized-programs](../110-econ-causal-policy-evaluation/sa-econ-evaluate-randomized-programs/SKILL.md) | analyze economic experiments with assignment-consistent inference |

## 111-econ-forecasting

| Skill | Purpose |
|---|---|
| [sa-econ-design-economic-forecasts](../111-econ-forecasting/sa-econ-design-economic-forecasts/SKILL.md) | evaluate economic forecasts under genuine information constraints |
| [sa-econ-fit-economic-time-series](../111-econ-forecasting/sa-econ-fit-economic-time-series/SKILL.md) | model economic dynamics with transparent statistical baselines |
| [sa-econ-analyze-multivariate-dynamics](../111-econ-forecasting/sa-econ-analyze-multivariate-dynamics/SKILL.md) | estimate joint economic dynamics and distinguish reduced-form from structural shocks |
| [sa-econ-model-economic-volatility](../111-econ-forecasting/sa-econ-model-economic-volatility/SKILL.md) | estimate volatility and risk under explicit distributional assumptions |
| [sa-econ-study-forecast-instability](../111-econ-forecasting/sa-econ-study-forecast-instability/SKILL.md) | diagnose revisions, regime changes and forecast ranking reversals |

## 112-econ-macro-structural

| Skill | Purpose |
|---|---|
| [sa-econ-solve-dynamic-economic-models](../112-econ-macro-structural/sa-econ-solve-dynamic-economic-models/SKILL.md) | solve economic decision problems with verified numerical accuracy |
| [sa-econ-model-household-heterogeneity](../112-econ-macro-structural/sa-econ-model-household-heterogeneity/SKILL.md) | study household risk, constraints and distributional responses |
| [sa-econ-analyze-sequence-space-equilibria](../112-econ-macro-structural/sa-econ-analyze-sequence-space-equilibria/SKILL.md) | study heterogeneous-agent equilibrium responses using sequence-space methods |
| [sa-econ-design-dsge-model-studies](../112-econ-macro-structural/sa-econ-design-dsge-model-studies/SKILL.md) | specify and verify DSGE model experiments |
| [sa-econ-study-fiscal-transition-paths](../112-econ-macro-structural/sa-econ-study-fiscal-transition-paths/SKILL.md) | analyze overlapping-generations fiscal reforms |
| [sa-econ-validate-structural-counterfactuals](../112-econ-macro-structural/sa-econ-validate-structural-counterfactuals/SKILL.md) | challenge structural predictions before economic interpretation |

## 113-econ-industrial-organization

| Skill | Purpose |
|---|---|
| [sa-econ-estimate-product-demand](../113-econ-industrial-organization/sa-econ-estimate-product-demand/SKILL.md) | estimate demand with defensible markets and instruments |
| [sa-econ-estimate-discrete-choice](../113-econ-industrial-organization/sa-econ-estimate-discrete-choice/SKILL.md) | model individual choice with justified utility and normalization |
| [sa-econ-evaluate-market-counterfactuals](../113-econ-industrial-organization/sa-econ-evaluate-market-counterfactuals/SKILL.md) | simulate pricing, merger and entry scenarios |
| [sa-econ-analyze-market-power](../113-econ-industrial-organization/sa-econ-analyze-market-power/SKILL.md) | study concentration, markups and distributional burden |
| [sa-econ-analyze-economic-games](../113-econ-industrial-organization/sa-econ-analyze-economic-games/SKILL.md) | derive and challenge strategic equilibrium mechanisms |

## 114-econ-fiscal-distribution

| Skill | Purpose |
|---|---|
| [sa-econ-model-tax-benefit-reforms](../114-econ-fiscal-distribution/sa-econ-model-tax-benefit-reforms/SKILL.md) | simulate tax-benefit changes under a verified jurisdiction and year |
| [sa-econ-measure-inequality-and-poverty](../114-econ-fiscal-distribution/sa-econ-measure-inequality-and-poverty/SKILL.md) | estimate distributional outcomes with meaningful income concepts |
| [sa-econ-analyze-reform-incidence](../114-econ-fiscal-distribution/sa-econ-analyze-reform-incidence/SKILL.md) | identify who gains, who loses and who finances a reform |
| [sa-econ-study-take-up-and-incentives](../114-econ-fiscal-distribution/sa-econ-study-take-up-and-incentives/SKILL.md) | analyze benefit participation, effective tax rates and behavioral margins |
| [sa-econ-compare-social-welfare](../114-econ-fiscal-distribution/sa-econ-compare-social-welfare/SKILL.md) | evaluate distributional tradeoffs under explicit ethical assumptions |

## 115-econ-spatial-environment

| Skill | Purpose |
|---|---|
| [sa-econ-analyze-spatial-economic-effects](../115-econ-spatial-environment/sa-econ-analyze-spatial-economic-effects/SKILL.md) | model regional dependence with transparent spatial structure |
| [sa-econ-study-policy-spillovers](../115-econ-spatial-environment/sa-econ-study-policy-spillovers/SKILL.md) | test whether policy effects propagate across units or markets |
| [sa-econ-analyze-input-output-footprints](../115-econ-spatial-environment/sa-econ-analyze-input-output-footprints/SKILL.md) | trace sectoral economic and environmental dependencies |
| [sa-econ-design-just-transition-studies](../115-econ-spatial-environment/sa-econ-design-just-transition-studies/SKILL.md) | evaluate climate and sectoral transitions with distributional consequences |

## 116-econ-optimization-equilibrium

| Skill | Purpose |
|---|---|
| [sa-econ-formulate-economic-planning](../116-econ-optimization-equilibrium/sa-econ-formulate-economic-planning/SKILL.md) | translate economic allocation problems into testable optimization models |
| [sa-econ-verify-economic-solvers](../116-econ-optimization-equilibrium/sa-econ-verify-economic-solvers/SKILL.md) | check optimization and equilibrium calculations before interpretation |
| [sa-econ-model-economic-equilibrium](../116-econ-optimization-equilibrium/sa-econ-model-economic-equilibrium/SKILL.md) | construct and validate equilibrium or CGE scenarios |
| [sa-econ-study-economic-robust-decisions](../116-econ-optimization-equilibrium/sa-econ-study-economic-robust-decisions/SKILL.md) | choose economic actions under uncertain parameters and models |

## 117-econ-policy-development

| Skill | Purpose |
|---|---|
| [sa-econ-develop-economic-policy](../117-econ-policy-development/sa-econ-develop-economic-policy/SKILL.md) | turn economic evidence into implementable welfare-oriented policy options |
| [sa-econ-design-anti-poverty-policy](../117-econ-policy-development/sa-econ-design-anti-poverty-policy/SKILL.md) | compare policies intended to reduce deprivation and inequality |
| [sa-econ-design-labor-and-service-policy](../117-econ-policy-development/sa-econ-design-labor-and-service-policy/SKILL.md) | evaluate interventions in jobs, skills and essential-service access |
| [sa-econ-assess-policy-cost-effectiveness](../117-econ-policy-development/sa-econ-assess-policy-cost-effectiveness/SKILL.md) | compare economic policy benefits and resource costs |
| [sa-econ-audit-policy-implementation](../117-econ-policy-development/sa-econ-audit-policy-implementation/SKILL.md) | test whether a policy can reach intended beneficiaries |
| [sa-econ-design-policy-pilots](../117-econ-policy-development/sa-econ-design-policy-pilots/SKILL.md) | test policy options with credible learning and harm detection |
| [sa-econ-communicate-policy-evidence](../117-econ-policy-development/sa-econ-communicate-policy-evidence/SKILL.md) | write actionable policy advice with traceable evidence and tradeoffs |

## 118-econ-validation-discovery

| Skill | Purpose |
|---|---|
| [sa-econ-replicate-economic-research](../118-econ-validation-discovery/sa-econ-replicate-economic-research/SKILL.md) | reproduce economic findings and explain discrepancies |
| [sa-econ-challenge-economic-findings](../118-econ-validation-discovery/sa-econ-challenge-economic-findings/SKILL.md) | attempt to refute a preferred economic result |
| [sa-econ-confirm-economic-discoveries](../118-econ-validation-discovery/sa-econ-confirm-economic-discoveries/SKILL.md) | test selected economic findings under frozen independent evaluation |
| [sa-econ-verify-economic-accounting](../118-econ-validation-discovery/sa-econ-verify-economic-accounting/SKILL.md) | check economic results against accounting identities and unit transformations |
| [sa-econ-prioritize-economic-learning](../118-econ-validation-discovery/sa-econ-prioritize-economic-learning/SKILL.md) | choose the next economic study by decision and scientific value |

## 119-fin-research-design

| Skill | Purpose |
|---|---|
| [sa-fin-lead-discovery](../119-fin-research-design/sa-fin-lead-discovery/SKILL.md) | investigate a financial question through a bounded scientific cycle |
| [sa-fin-generate-research-ideas](../119-fin-research-design/sa-fin-generate-research-ideas/SKILL.md) | develop original finance questions with institutional and social value |
| [sa-fin-build-financial-mechanisms](../119-fin-research-design/sa-fin-build-financial-mechanisms/SKILL.md) | translate financial intuition into falsifiable behavioral and institutional models |
| [sa-fin-design-financial-identification](../119-fin-research-design/sa-fin-design-financial-identification/SKILL.md) | choose credible evidence for a financial causal question |
| [sa-fin-design-financial-studies](../119-fin-research-design/sa-fin-design-financial-studies/SKILL.md) | freeze a feasible financial research protocol |
| [sa-fin-map-financial-evidence](../119-fin-research-design/sa-fin-map-financial-evidence/SKILL.md) | synthesize financial findings into a tractable institutional research gap |

## 120-fin-data-measurement

| Skill | Purpose |
|---|---|
| [sa-fin-acquire-financial-data](../120-fin-data-measurement/sa-fin-acquire-financial-data/SKILL.md) | retrieve financial data with auditable definitions and source identities |
| [sa-fin-build-point-in-time-panels](../120-fin-data-measurement/sa-fin-build-point-in-time-panels/SKILL.md) | construct financial panels using information available at each decision |
| [sa-fin-harmonize-financial-conventions](../120-fin-data-measurement/sa-fin-harmonize-financial-conventions/SKILL.md) | preserve instrument and market meaning across financial calculations |
| [sa-fin-audit-financial-universes](../120-fin-data-measurement/sa-fin-audit-financial-universes/SKILL.md) | detect survivorship and entity-selection bias in finance datasets |
| [sa-fin-engineer-financial-measures](../120-fin-data-measurement/sa-fin-engineer-financial-measures/SKILL.md) | construct interpretable financial features without timing leakage |
| [sa-fin-audit-finance-source-coverage](../120-fin-data-measurement/sa-fin-audit-finance-source-coverage/SKILL.md) | select documented financial operations without overstating collected evidence |

## 121-fin-pricing-risk

| Skill | Purpose |
|---|---|
| [sa-fin-construct-financial-curves](../121-fin-pricing-risk/sa-fin-construct-financial-curves/SKILL.md) | build discount, forward and credit curves with verified conventions |
| [sa-fin-price-fixed-income-contracts](../121-fin-pricing-risk/sa-fin-price-fixed-income-contracts/SKILL.md) | value bonds and swaps with transparent cash-flow accounting |
| [sa-fin-price-financial-derivatives](../121-fin-pricing-risk/sa-fin-price-financial-derivatives/SKILL.md) | compare derivative valuation methods under explicit model assumptions |
| [sa-fin-calibrate-financial-models](../121-fin-pricing-risk/sa-fin-calibrate-financial-models/SKILL.md) | estimate pricing-model parameters without hiding identification or numerical failures |
| [sa-fin-verify-sensitivities-and-hedges](../121-fin-pricing-risk/sa-fin-verify-sensitivities-and-hedges/SKILL.md) | test financial risk sensitivities and hedge behavior |
| [sa-fin-analyze-exposure-and-xva](../121-fin-pricing-risk/sa-fin-analyze-exposure-and-xva/SKILL.md) | study counterparty exposure and XVA under explicit contracts and scenarios |

## 122-fin-portfolio-allocation

| Skill | Purpose |
|---|---|
| [sa-fin-design-investment-objectives](../122-fin-portfolio-allocation/sa-fin-design-investment-objectives/SKILL.md) | formulate portfolio objectives tied to beneficiaries and liabilities |
| [sa-fin-estimate-financial-risk-inputs](../122-fin-portfolio-allocation/sa-fin-estimate-financial-risk-inputs/SKILL.md) | estimate returns, covariance and tail inputs with honest uncertainty |
| [sa-fin-optimize-financial-portfolios](../122-fin-portfolio-allocation/sa-fin-optimize-financial-portfolios/SKILL.md) | solve portfolio allocations with verified objectives and feasible constraints |
| [sa-fin-study-rebalancing-and-liquidity](../122-fin-portfolio-allocation/sa-fin-study-rebalancing-and-liquidity/SKILL.md) | compare dynamic allocation policies under realistic trading frictions |
| [sa-fin-evaluate-allocation-robustness](../122-fin-portfolio-allocation/sa-fin-evaluate-allocation-robustness/SKILL.md) | test whether portfolio choices survive uncertainty and objective changes |

## 123-fin-empirical-finance

| Skill | Purpose |
|---|---|
| [sa-fin-estimate-asset-pricing-models](../123-fin-empirical-finance/sa-fin-estimate-asset-pricing-models/SKILL.md) | test financial factor models with consistent returns and inference |
| [sa-fin-analyze-financial-time-series](../123-fin-empirical-finance/sa-fin-analyze-financial-time-series/SKILL.md) | study financial dynamics with transparent statistical baselines |
| [sa-fin-model-volatility-and-dependence](../123-fin-empirical-finance/sa-fin-model-volatility-and-dependence/SKILL.md) | study financial volatility and changing asset dependence |
| [sa-fin-measure-financial-performance](../123-fin-empirical-finance/sa-fin-measure-financial-performance/SKILL.md) | calculate interpretable risk-adjusted financial outcomes |
| [sa-fin-design-financial-inference](../123-fin-empirical-finance/sa-fin-design-financial-inference/SKILL.md) | align finance uncertainty with dependence and researcher selection |
| [sa-fin-study-market-microstructure](../123-fin-empirical-finance/sa-fin-study-market-microstructure/SKILL.md) | investigate liquidity, jumps and intraday financial mechanisms |

## 124-fin-strategy-execution

| Skill | Purpose |
|---|---|
| [sa-fin-design-strategy-research](../124-fin-strategy-execution/sa-fin-design-strategy-research/SKILL.md) | test a proposed financial mechanism without overfitting a strategy search |
| [sa-fin-verify-backtest-accounting](../124-fin-strategy-execution/sa-fin-verify-backtest-accounting/SKILL.md) | check trading simulation cash, positions and P&L |
| [sa-fin-audit-backtest-leakage](../124-fin-strategy-execution/sa-fin-audit-backtest-leakage/SKILL.md) | detect future information and selection artifacts in financial backtests |
| [sa-fin-model-order-execution](../124-fin-strategy-execution/sa-fin-model-order-execution/SKILL.md) | study execution assumptions with latency, queue and liquidity sensitivity |
| [sa-fin-evaluate-net-strategy-capacity](../124-fin-strategy-execution/sa-fin-evaluate-net-strategy-capacity/SKILL.md) | study whether strategy gains survive costs, financing and scale |
| [sa-fin-challenge-strategy-discoveries](../124-fin-strategy-execution/sa-fin-challenge-strategy-discoveries/SKILL.md) | attempt to refute a selected financial strategy finding |

## 125-fin-credit-consumers

| Skill | Purpose |
|---|---|
| [sa-fin-define-credit-outcomes](../125-fin-credit-consumers/sa-fin-define-credit-outcomes/SKILL.md) | specify credit-risk and consumer-outcome targets |
| [sa-fin-estimate-credit-risk](../125-fin-credit-consumers/sa-fin-estimate-credit-risk/SKILL.md) | build and validate credit-risk models on an explicit population |
| [sa-fin-model-default-and-prepayment-time](../125-fin-credit-consumers/sa-fin-model-default-and-prepayment-time/SKILL.md) | study time-to-event credit outcomes under censoring |
| [sa-fin-audit-credit-access-and-harm](../125-fin-credit-consumers/sa-fin-audit-credit-access-and-harm/SKILL.md) | evaluate credit models and rules for exclusion and borrower burden |
| [sa-fin-study-household-financial-resilience](../125-fin-credit-consumers/sa-fin-study-household-financial-resilience/SKILL.md) | analyze household liquidity, debt and consumption protection |

## 126-fin-insurance-risk

| Skill | Purpose |
|---|---|
| [sa-fin-construct-claims-triangles](../126-fin-insurance-risk/sa-fin-construct-claims-triangles/SKILL.md) | prepare insurance loss data with consistent exposure and valuation dates |
| [sa-fin-estimate-insurance-reserves](../126-fin-insurance-risk/sa-fin-estimate-insurance-reserves/SKILL.md) | compare reserving methods under explicit loss-development assumptions |
| [sa-fin-model-insurance-losses](../126-fin-insurance-risk/sa-fin-model-insurance-losses/SKILL.md) | study frequency, severity and aggregate insurance losses |
| [sa-fin-quantify-reserve-uncertainty](../126-fin-insurance-risk/sa-fin-quantify-reserve-uncertainty/SKILL.md) | separate process, parameter and model uncertainty in reserves |
| [sa-fin-evaluate-insurance-institutions](../126-fin-insurance-risk/sa-fin-evaluate-insurance-institutions/SKILL.md) | compare insurance solvency and policyholder protection outcomes |

## 127-fin-systemic-institutions

| Skill | Purpose |
|---|---|
| [sa-fin-reconstruct-financial-networks](../127-fin-systemic-institutions/sa-fin-reconstruct-financial-networks/SKILL.md) | build financial exposure networks with accountable uncertainty |
| [sa-fin-model-contagion-and-fire-sales](../127-fin-systemic-institutions/sa-fin-model-contagion-and-fire-sales/SKILL.md) | test financial transmission mechanisms in systemic stress |
| [sa-fin-design-financial-stress-tests](../127-fin-systemic-institutions/sa-fin-design-financial-stress-tests/SKILL.md) | construct interpretable institution and system stress exercises |
| [sa-fin-study-bank-funding-and-liquidity](../127-fin-systemic-institutions/sa-fin-study-bank-funding-and-liquidity/SKILL.md) | analyze funding fragility and liquidity protection mechanisms |
| [sa-fin-evaluate-institutional-resilience](../127-fin-systemic-institutions/sa-fin-evaluate-institutional-resilience/SKILL.md) | compare financial institutions using resilience, service and accountability outcomes |

## 128-fin-climate-transition

| Skill | Purpose |
|---|---|
| [sa-fin-design-climate-finance-studies](../128-fin-climate-transition/sa-fin-design-climate-finance-studies/SKILL.md) | formulate financial climate-risk questions with explicit evidence boundaries |
| [sa-fin-map-climate-financial-exposures](../128-fin-climate-transition/sa-fin-map-climate-financial-exposures/SKILL.md) | link climate scenarios and financial exposures without unit or timing errors |
| [sa-fin-simulate-transition-risk](../128-fin-climate-transition/sa-fin-simulate-transition-risk/SKILL.md) | study conditional transition losses and financial feedback |
| [sa-fin-study-physical-financial-risk](../128-fin-climate-transition/sa-fin-study-physical-financial-risk/SKILL.md) | evaluate financial consequences of physical hazards |
| [sa-fin-evaluate-just-financial-transitions](../128-fin-climate-transition/sa-fin-evaluate-just-financial-transitions/SKILL.md) | compare transition-finance policies for resilience and human outcomes |

## 129-fin-financial-policy

| Skill | Purpose |
|---|---|
| [sa-fin-develop-financial-policy](../129-fin-financial-policy/sa-fin-develop-financial-policy/SKILL.md) | design evidence-led financial policies that improve institutions and human welfare |
| [sa-fin-design-prudential-policy](../129-fin-financial-policy/sa-fin-design-prudential-policy/SKILL.md) | compare financial resilience policies under explicit institutional constraints |
| [sa-fin-design-consumer-finance-policy](../129-fin-financial-policy/sa-fin-design-consumer-finance-policy/SKILL.md) | compare financial rules for consumer protection and meaningful access |
| [sa-fin-study-incentives-and-governance](../129-fin-financial-policy/sa-fin-study-incentives-and-governance/SKILL.md) | investigate institutional incentives, accountability and risk transfer |
| [sa-fin-design-financial-inclusion-policy](../129-fin-financial-policy/sa-fin-design-financial-inclusion-policy/SKILL.md) | improve useful financial access without shifting hidden risks to users |
| [sa-fin-compare-financial-policy-incidence](../129-fin-financial-policy/sa-fin-compare-financial-policy-incidence/SKILL.md) | trace policy gains, losses and risk transfers across financial stakeholders |
| [sa-fin-design-financial-policy-pilots](../129-fin-financial-policy/sa-fin-design-financial-policy-pilots/SKILL.md) | test institutional financial reforms with credible learning and harm detection |
| [sa-fin-communicate-financial-policy-evidence](../129-fin-financial-policy/sa-fin-communicate-financial-policy-evidence/SKILL.md) | write accountable financial-policy advice with traceable tradeoffs |

## 130-fin-validation-discovery

| Skill | Purpose |
|---|---|
| [sa-fin-verify-financial-reference-cases](../130-fin-validation-discovery/sa-fin-verify-financial-reference-cases/SKILL.md) | check finance calculations against independent identities and tiny cases |
| [sa-fin-replicate-financial-research](../130-fin-validation-discovery/sa-fin-replicate-financial-research/SKILL.md) | reproduce finance findings and explain data or implementation discrepancies |
| [sa-fin-challenge-financial-findings](../130-fin-validation-discovery/sa-fin-challenge-financial-findings/SKILL.md) | attempt to refute a preferred financial mechanism or policy conclusion |
| [sa-fin-confirm-financial-discoveries](../130-fin-validation-discovery/sa-fin-confirm-financial-discoveries/SKILL.md) | test selected finance findings under frozen independent evaluation |
| [sa-fin-prioritize-financial-learning](../130-fin-validation-discovery/sa-fin-prioritize-financial-learning/SKILL.md) | choose the next finance study by scientific and institutional value |

## 131-phy-research-design

| Skill | Purpose |
|---|---|
| [sa-phy-lead-discovery](../131-phy-research-design/sa-phy-lead-discovery/SKILL.md) | investigate a physical question through a bounded scientific cycle |
| [sa-phy-generate-research-ideas](../131-phy-research-design/sa-phy-generate-research-ideas/SKILL.md) | develop original and testable physical research questions |
| [sa-phy-build-competing-physical-models](../131-phy-research-design/sa-phy-build-competing-physical-models/SKILL.md) | translate physical intuition into competing quantitative mechanisms |
| [sa-phy-design-physical-studies](../131-phy-research-design/sa-phy-design-physical-studies/SKILL.md) | freeze an informative physics experiment or simulation protocol |
| [sa-phy-select-discriminating-observables](../131-phy-research-design/sa-phy-select-discriminating-observables/SKILL.md) | choose measurements that separate rival physical explanations |
| [sa-phy-audit-physics-source-support](../131-phy-research-design/sa-phy-audit-physics-source-support/SKILL.md) | choose documented physical operations without overstating the compact source archive |

## 132-phy-mathematical-models

| Skill | Purpose |
|---|---|
| [sa-phy-specify-physical-models](../132-phy-mathematical-models/sa-phy-specify-physical-models/SKILL.md) | make governing equations and physical assumptions explicit |
| [sa-phy-verify-units-and-conventions](../132-phy-mathematical-models/sa-phy-verify-units-and-conventions/SKILL.md) | prevent dimensional, sign and normalization errors in physics |
| [sa-phy-nondimensionalize-physical-systems](../132-phy-mathematical-models/sa-phy-nondimensionalize-physical-systems/SKILL.md) | identify controlling scales and dimensionless physical regimes |
| [sa-phy-derive-and-check-physical-relations](../132-phy-mathematical-models/sa-phy-derive-and-check-physical-relations/SKILL.md) | combine symbolic derivations with independent numerical checks |
| [sa-phy-analyze-symmetries-and-conservation](../132-phy-mathematical-models/sa-phy-analyze-symmetries-and-conservation/SKILL.md) | derive and test physical invariants and selection rules |
| [sa-phy-study-limits-and-precision](../132-phy-mathematical-models/sa-phy-study-limits-and-precision/SKILL.md) | separate asymptotic physics from floating-point or cancellation artifacts |

## 133-phy-numerical-methods

| Skill | Purpose |
|---|---|
| [sa-phy-solve-physical-linear-systems](../133-phy-numerical-methods/sa-phy-solve-physical-linear-systems/SKILL.md) | solve discretized physical equations with justified numerical diagnostics |
| [sa-phy-solve-physical-eigenproblems](../133-phy-numerical-methods/sa-phy-solve-physical-eigenproblems/SKILL.md) | calculate and track physically meaningful eigenmodes |
| [sa-phy-integrate-physical-dynamics](../133-phy-numerical-methods/sa-phy-integrate-physical-dynamics/SKILL.md) | choose and validate time integration for physical systems |
| [sa-phy-differentiate-physical-models](../133-phy-numerical-methods/sa-phy-differentiate-physical-models/SKILL.md) | verify gradients and sensitivities in physical inference or design |
| [sa-phy-analyze-numerical-error-budgets](../133-phy-numerical-methods/sa-phy-analyze-numerical-error-budgets/SKILL.md) | separate numerical error sources before physical claims |
| [sa-phy-scale-reproducible-physics-computation](../133-phy-numerical-methods/sa-phy-scale-reproducible-physics-computation/SKILL.md) | scale physical calculations without changing scientific semantics |

## 134-phy-continuum-pde

| Skill | Purpose |
|---|---|
| [sa-phy-derive-weak-physical-formulations](../134-phy-continuum-pde/sa-phy-derive-weak-physical-formulations/SKILL.md) | translate governing PDEs into consistent weak formulations |
| [sa-phy-design-meshes-and-boundaries](../134-phy-continuum-pde/sa-phy-design-meshes-and-boundaries/SKILL.md) | preserve geometry and boundary meaning in discretized physics |
| [sa-phy-solve-finite-element-physics](../134-phy-continuum-pde/sa-phy-solve-finite-element-physics/SKILL.md) | compare finite-element solutions with verified physical observables |
| [sa-phy-solve-spectral-physical-systems](../134-phy-continuum-pde/sa-phy-solve-spectral-physical-systems/SKILL.md) | study PDE dynamics with controlled spectral truncation |
| [sa-phy-couple-physical-subsystems](../134-phy-continuum-pde/sa-phy-couple-physical-subsystems/SKILL.md) | construct consistent multiphysics couplings |
| [sa-phy-test-reduced-physical-models](../134-phy-continuum-pde/sa-phy-test-reduced-physical-models/SKILL.md) | evaluate whether a reduced model preserves the relevant physics |

## 135-phy-electromagnetics

| Skill | Purpose |
|---|---|
| [sa-phy-simulate-electromagnetic-fields](../135-phy-electromagnetics/sa-phy-simulate-electromagnetic-fields/SKILL.md) | study Maxwell dynamics with verified boundaries and normalization |
| [sa-phy-study-photonic-bands](../135-phy-electromagnetics/sa-phy-study-photonic-bands/SKILL.md) | investigate periodic electromagnetic modes and gaps |
| [sa-phy-solve-boundary-electromagnetics](../135-phy-electromagnetics/sa-phy-solve-boundary-electromagnetics/SKILL.md) | study scattering or electrostatics with boundary-element methods |
| [sa-phy-measure-scattering-and-resonances](../135-phy-electromagnetics/sa-phy-measure-scattering-and-resonances/SKILL.md) | extract electromagnetic observables without normalization artifacts |
| [sa-phy-design-and-challenge-photonic-structures](../135-phy-electromagnetics/sa-phy-design-and-challenge-photonic-structures/SKILL.md) | test physical design hypotheses with verified sensitivities and independent conditions |

## 136-phy-materials-atomistics

| Skill | Purpose |
|---|---|
| [sa-phy-simulate-atomistic-dynamics](../136-phy-materials-atomistics/sa-phy-simulate-atomistic-dynamics/SKILL.md) | study atomic motion under explicit interaction and ensemble assumptions |
| [sa-phy-estimate-thermodynamic-observables](../136-phy-materials-atomistics/sa-phy-estimate-thermodynamic-observables/SKILL.md) | infer thermodynamic quantities from correlated physical samples |
| [sa-phy-study-electronic-structure](../136-phy-materials-atomistics/sa-phy-study-electronic-structure/SKILL.md) | compare electronic-structure predictions under controlled approximation and convergence |
| [sa-phy-analyze-crystals-and-phases](../136-phy-materials-atomistics/sa-phy-analyze-crystals-and-phases/SKILL.md) | study structural and phase hypotheses with explicit reference states |
| [sa-phy-study-vibrations-and-phonons](../136-phy-materials-atomistics/sa-phy-study-vibrations-and-phonons/SKILL.md) | investigate vibrational spectra and stability with controlled force constants |
| [sa-phy-analyze-molecular-transport](../136-phy-materials-atomistics/sa-phy-analyze-molecular-transport/SKILL.md) | extract dynamical correlations and transport observables from trajectories |

## 137-phy-quantum-physics

| Skill | Purpose |
|---|---|
| [sa-phy-construct-quantum-models](../137-phy-quantum-physics/sa-phy-construct-quantum-models/SKILL.md) | build Hamiltonians and operators with verified conventions |
| [sa-phy-simulate-open-quantum-dynamics](../137-phy-quantum-physics/sa-phy-simulate-open-quantum-dynamics/SKILL.md) | study dissipation and coherence under explicit open-system assumptions |
| [sa-phy-study-quantum-many-body-states](../137-phy-quantum-physics/sa-phy-study-quantum-many-body-states/SKILL.md) | compare many-body ground or excited states with controlled approximation |
| [sa-phy-study-quantum-transport](../137-phy-quantum-physics/sa-phy-study-quantum-transport/SKILL.md) | test transport mechanisms in tight-binding systems |
| [sa-phy-study-quantum-quenches](../137-phy-quantum-physics/sa-phy-study-quantum-quenches/SKILL.md) | investigate nonequilibrium quantum dynamics with controlled time and state truncation |
| [sa-phy-interpret-quantum-observables](../137-phy-quantum-physics/sa-phy-interpret-quantum-observables/SKILL.md) | connect quantum numerical outputs to physical and measurable claims |

## 138-phy-fluids-transport

| Skill | Purpose |
|---|---|
| [sa-phy-solve-conservation-laws](../138-phy-fluids-transport/sa-phy-solve-conservation-laws/SKILL.md) | study wave and flux dynamics with verified conservation |
| [sa-phy-study-incompressible-flow](../138-phy-fluids-transport/sa-phy-study-incompressible-flow/SKILL.md) | investigate viscous flow under controlled pressure and boundary treatment |
| [sa-phy-study-compressible-waves](../138-phy-fluids-transport/sa-phy-study-compressible-waves/SKILL.md) | investigate compressible flow and wave mechanisms |
| [sa-phy-study-diffusion-and-phase-fields](../138-phy-fluids-transport/sa-phy-study-diffusion-and-phase-fields/SKILL.md) | test transport and phase-field mechanisms with conservation and scale checks |
| [sa-phy-challenge-flow-closures](../138-phy-fluids-transport/sa-phy-challenge-flow-closures/SKILL.md) | evaluate turbulence or transport closures against discriminating evidence |

## 139-phy-particles-detectors

| Skill | Purpose |
|---|---|
| [sa-phy-simulate-particle-transport](../139-phy-particles-detectors/sa-phy-simulate-particle-transport/SKILL.md) | study particle passage through matter with controlled physical settings |
| [sa-phy-model-detector-response](../139-phy-particles-detectors/sa-phy-model-detector-response/SKILL.md) | connect particle-level simulation to measured detector observables |
| [sa-phy-analyze-weighted-physical-events](../139-phy-particles-detectors/sa-phy-analyze-weighted-physical-events/SKILL.md) | estimate event observables with consistent weights and selections |
| [sa-phy-test-physical-signal-models](../139-phy-particles-detectors/sa-phy-test-physical-signal-models/SKILL.md) | evaluate candidate signals with nuisance and selection-aware inference |
| [sa-phy-preserve-ragged-event-data](../139-phy-particles-detectors/sa-phy-preserve-ragged-event-data/SKILL.md) | maintain event meaning through nested arrays and ROOT interoperability |

## 140-phy-astro-plasma

| Skill | Purpose |
|---|---|
| [sa-phy-verify-space-time-coordinates](../140-phy-astro-plasma/sa-phy-verify-space-time-coordinates/SKILL.md) | preserve astronomical coordinate and time semantics |
| [sa-phy-study-gravitational-dynamics](../140-phy-astro-plasma/sa-phy-study-gravitational-dynamics/SKILL.md) | investigate N-body mechanisms with controlled integrators and conservation |
| [sa-phy-analyze-astrophysical-fields](../140-phy-astro-plasma/sa-phy-analyze-astrophysical-fields/SKILL.md) | extract physical observables from mesh and particle simulations |
| [sa-phy-study-solar-observations](../140-phy-astro-plasma/sa-phy-study-solar-observations/SKILL.md) | investigate solar measurements with calibration and geometry context |
| [sa-phy-evaluate-plasma-regimes](../140-phy-astro-plasma/sa-phy-evaluate-plasma-regimes/SKILL.md) | use plasma formulas under explicit physical validity conditions |
| [sa-phy-simulate-kinetic-plasmas](../140-phy-astro-plasma/sa-phy-simulate-kinetic-plasmas/SKILL.md) | study particle-in-cell dynamics with controlled numerical artifacts |
| [sa-phy-test-plasma-instabilities](../140-phy-astro-plasma/sa-phy-test-plasma-instabilities/SKILL.md) | discriminate plasma wave or instability mechanisms |

## 141-phy-experimental-inference

| Skill | Purpose |
|---|---|
| [sa-phy-design-calibrated-physical-measurements](../141-phy-experimental-inference/sa-phy-design-calibrated-physical-measurements/SKILL.md) | link physical quantities to apparatus and traceable calibration |
| [sa-phy-fit-identifiable-physical-models](../141-phy-experimental-inference/sa-phy-fit-identifiable-physical-models/SKILL.md) | infer physical parameters with explicit measurement and nuisance models |
| [sa-phy-quantify-physical-uncertainty](../141-phy-experimental-inference/sa-phy-quantify-physical-uncertainty/SKILL.md) | propagate correlated statistical and systematic uncertainties |
| [sa-phy-perform-bayesian-physical-inference](../141-phy-experimental-inference/sa-phy-perform-bayesian-physical-inference/SKILL.md) | study physical parameter uncertainty with explicit priors and validated sampling |
| [sa-phy-design-physical-inverse-studies](../141-phy-experimental-inference/sa-phy-design-physical-inverse-studies/SKILL.md) | infer hidden physical structure without confusing regularization with evidence |
| [sa-phy-design-next-physical-experiments](../141-phy-experimental-inference/sa-phy-design-next-physical-experiments/SKILL.md) | choose measurements that reduce consequential physical uncertainty |

## 142-phy-validation-discovery

| Skill | Purpose |
|---|---|
| [sa-phy-verify-physical-reference-cases](../142-phy-validation-discovery/sa-phy-verify-physical-reference-cases/SKILL.md) | check physics calculations against independent analytic or tiny numerical references |
| [sa-phy-challenge-physical-findings](../142-phy-validation-discovery/sa-phy-challenge-physical-findings/SKILL.md) | attempt to refute a preferred physical mechanism or discovery claim |
| [sa-phy-confirm-physical-discoveries](../142-phy-validation-discovery/sa-phy-confirm-physical-discoveries/SKILL.md) | test selected physical findings under frozen independent confirmation |
| [sa-phy-replicate-physics-studies](../142-phy-validation-discovery/sa-phy-replicate-physics-studies/SKILL.md) | reproduce physical results and attribute discrepancies |
| [sa-phy-audit-physical-discovery-evidence](../142-phy-validation-discovery/sa-phy-audit-physical-discovery-evidence/SKILL.md) | match physics claims to the strongest evidence actually obtained |
| [sa-phy-prioritize-physics-learning](../142-phy-validation-discovery/sa-phy-prioritize-physics-learning/SKILL.md) | choose the next physics study by explanatory value and feasibility |

## 143-bio-research-design

| Skill | Purpose |
|---|---|
| [sa-bio-lead-discovery](../143-bio-research-design/sa-bio-lead-discovery/SKILL.md) | investigate a biological question through a bounded scientific cycle |
| [sa-bio-generate-research-ideas](../143-bio-research-design/sa-bio-generate-research-ideas/SKILL.md) | develop original and testable questions from biological evidence |
| [sa-bio-build-biological-mechanisms](../143-bio-research-design/sa-bio-build-biological-mechanisms/SKILL.md) | translate biological intuition into rival quantitative models |
| [sa-bio-map-biological-evidence](../143-bio-research-design/sa-bio-map-biological-evidence/SKILL.md) | synthesize biological studies into a tractable research gap |
| [sa-bio-select-discriminating-readouts](../143-bio-research-design/sa-bio-select-discriminating-readouts/SKILL.md) | choose measurements that separate biological mechanisms |
| [sa-bio-audit-biological-source-support](../143-bio-research-design/sa-bio-audit-biological-source-support/SKILL.md) | select documented biological methods without overstating archive coverage |

## 144-bio-experimental-design

| Skill | Purpose |
|---|---|
| [sa-bio-design-biological-studies](../144-bio-experimental-design/sa-bio-design-biological-studies/SKILL.md) | freeze an informative biological experiment or computational study |
| [sa-bio-resolve-biological-replication](../144-bio-experimental-design/sa-bio-resolve-biological-replication/SKILL.md) | identify experimental units and avoid biological pseudoreplication |
| [sa-bio-audit-batch-and-confounding](../144-bio-experimental-design/sa-bio-audit-batch-and-confounding/SKILL.md) | separate biological variation from batch and selection artifacts |
| [sa-bio-model-biological-measurements](../144-bio-experimental-design/sa-bio-model-biological-measurements/SKILL.md) | link latent biological quantities to imperfect assay observations |
| [sa-bio-perform-biological-inference](../144-bio-experimental-design/sa-bio-perform-biological-inference/SKILL.md) | estimate biological effects with uncertainty and dependence-aware diagnostics |
| [sa-bio-design-next-biological-experiments](../144-bio-experimental-design/sa-bio-design-next-biological-experiments/SKILL.md) | choose a feasible next study that distinguishes biological explanations |

## 145-bio-sequence-genomics

| Skill | Purpose |
|---|---|
| [sa-bio-validate-biological-sequences](../145-bio-sequence-genomics/sa-bio-validate-biological-sequences/SKILL.md) | preserve biological sequence meaning during parsing and transformation |
| [sa-bio-audit-genomic-coordinates](../145-bio-sequence-genomics/sa-bio-audit-genomic-coordinates/SKILL.md) | prevent reference and interval errors in genomic comparisons |
| [sa-bio-audit-sequencing-evidence](../145-bio-sequence-genomics/sa-bio-audit-sequencing-evidence/SKILL.md) | assess read-level support for a genomic observation |
| [sa-bio-interpret-genotype-data](../145-bio-sequence-genomics/sa-bio-interpret-genotype-data/SKILL.md) | construct valid genotype summaries from variant files |
| [sa-bio-compare-sequences-and-annotations](../145-bio-sequence-genomics/sa-bio-compare-sequences-and-annotations/SKILL.md) | test biological sequence similarities without overstating function |

## 146-bio-bulk-omics

| Skill | Purpose |
|---|---|
| [sa-bio-construct-omics-study-objects](../146-bio-bulk-omics/sa-bio-construct-omics-study-objects/SKILL.md) | align assay matrices with biological samples and features |
| [sa-bio-estimate-differential-expression](../146-bio-bulk-omics/sa-bio-estimate-differential-expression/SKILL.md) | estimate condition-dependent gene expression with biological replication |
| [sa-bio-design-omics-contrasts](../146-bio-bulk-omics/sa-bio-design-omics-contrasts/SKILL.md) | translate biological comparisons into identifiable statistical contrasts |
| [sa-bio-challenge-omics-normalization](../146-bio-bulk-omics/sa-bio-challenge-omics-normalization/SKILL.md) | assess whether normalization changes the biological question |
| [sa-bio-test-functional-enrichment](../146-bio-bulk-omics/sa-bio-test-functional-enrichment/SKILL.md) | interpret gene sets with valid backgrounds and selection-aware inference |
| [sa-bio-infer-molecular-activities](../146-bio-bulk-omics/sa-bio-infer-molecular-activities/SKILL.md) | estimate functional activity proxies from omics measurements |

## 147-bio-single-cell

| Skill | Purpose |
|---|---|
| [sa-bio-audit-single-cell-quality](../147-bio-single-cell/sa-bio-audit-single-cell-quality/SKILL.md) | evaluate cell-level quality without erasing biological states |
| [sa-bio-model-single-cell-variation](../147-bio-single-cell/sa-bio-model-single-cell-variation/SKILL.md) | separate technical sampling from cellular and donor variation |
| [sa-bio-identify-cell-states](../147-bio-single-cell/sa-bio-identify-cell-states/SKILL.md) | define reproducible cellular states with uncertainty |
| [sa-bio-integrate-cellular-datasets](../147-bio-single-cell/sa-bio-integrate-cellular-datasets/SKILL.md) | align cellular datasets while preserving the target biological variation |
| [sa-bio-estimate-cell-population-effects](../147-bio-single-cell/sa-bio-estimate-cell-population-effects/SKILL.md) | compare cellular abundance and expression across biological conditions |
| [sa-bio-challenge-cellular-trajectories](../147-bio-single-cell/sa-bio-challenge-cellular-trajectories/SKILL.md) | evaluate inferred biological progressions without confusing them with measured time |
| [sa-bio-transfer-cellular-annotations](../147-bio-single-cell/sa-bio-transfer-cellular-annotations/SKILL.md) | evaluate cell labels and models on genuinely new biological samples |

## 148-bio-spatial-perturbation

| Skill | Purpose |
|---|---|
| [sa-bio-align-spatial-biological-data](../148-bio-spatial-perturbation/sa-bio-align-spatial-biological-data/SKILL.md) | preserve physical correspondence across tissue images and molecular measurements |
| [sa-bio-test-spatial-organization](../148-bio-spatial-perturbation/sa-bio-test-spatial-organization/SKILL.md) | evaluate tissue organization with appropriate spatial null models |
| [sa-bio-integrate-biological-modalities](../148-bio-spatial-perturbation/sa-bio-integrate-biological-modalities/SKILL.md) | combine molecular modalities without inventing cell correspondence |
| [sa-bio-analyze-perturbation-responses](../148-bio-spatial-perturbation/sa-bio-analyze-perturbation-responses/SKILL.md) | estimate biological responses while preserving perturbation assignment and controls |
| [sa-bio-analyze-chromatin-accessibility](../148-bio-spatial-perturbation/sa-bio-analyze-chromatin-accessibility/SKILL.md) | interpret accessibility patterns with valid genomic and sample conventions |
| [sa-bio-analyze-immune-repertoires](../148-bio-spatial-perturbation/sa-bio-analyze-immune-repertoires/SKILL.md) | compare receptor repertoires with explicit clonotype and sampling assumptions |

## 149-bio-microbiome

| Skill | Purpose |
|---|---|
| [sa-bio-infer-amplicon-features](../149-bio-microbiome/sa-bio-infer-amplicon-features/SKILL.md) | construct defensible amplicon sequence features from documented inputs |
| [sa-bio-audit-microbial-contamination](../149-bio-microbiome/sa-bio-audit-microbial-contamination/SKILL.md) | distinguish microbial signal from sampling and laboratory contamination |
| [sa-bio-analyze-microbial-composition](../149-bio-microbiome/sa-bio-analyze-microbial-composition/SKILL.md) | compare microbial communities without confusing relative and absolute abundance |
| [sa-bio-compare-community-diversity](../149-bio-microbiome/sa-bio-compare-community-diversity/SKILL.md) | test ecological diversity with valid sampling and dependence assumptions |
| [sa-bio-test-microbial-interactions](../149-bio-microbiome/sa-bio-test-microbial-interactions/SKILL.md) | develop testable ecological explanations from microbial associations |

## 150-bio-imaging

| Skill | Purpose |
|---|---|
| [sa-bio-calibrate-biological-images](../150-bio-imaging/sa-bio-calibrate-biological-images/SKILL.md) | preserve quantitative biological meaning through image processing |
| [sa-bio-segment-biological-objects](../150-bio-imaging/sa-bio-segment-biological-objects/SKILL.md) | measure cells or structures using validated segmentation |
| [sa-bio-measure-cellular-phenotypes](../150-bio-imaging/sa-bio-measure-cellular-phenotypes/SKILL.md) | estimate biological phenotypes from images without pseudoreplication |
| [sa-bio-analyze-biological-image-dynamics](../150-bio-imaging/sa-bio-analyze-biological-image-dynamics/SKILL.md) | interpret time-lapse observations with calibrated tracking and sampling |
| [sa-bio-challenge-image-based-discoveries](../150-bio-imaging/sa-bio-challenge-image-based-discoveries/SKILL.md) | test whether an imaging result reflects biology or acquisition artifacts |

## 151-bio-molecular-biophysics

| Skill | Purpose |
|---|---|
| [sa-bio-standardize-molecular-representations](../151-bio-molecular-biophysics/sa-bio-standardize-molecular-representations/SKILL.md) | preserve chemical identity in biological compound datasets |
| [sa-bio-design-biomolecular-simulations](../151-bio-molecular-biophysics/sa-bio-design-biomolecular-simulations/SKILL.md) | choose physically justified molecular simulations for a biological question |
| [sa-bio-analyze-biomolecular-dynamics](../151-bio-molecular-biophysics/sa-bio-analyze-biomolecular-dynamics/SKILL.md) | estimate molecular observables with appropriate sampling uncertainty |
| [sa-bio-test-molecular-interactions](../151-bio-molecular-biophysics/sa-bio-test-molecular-interactions/SKILL.md) | evaluate structural and simulation evidence for molecular interactions |
| [sa-bio-evaluate-molecular-predictors](../151-bio-molecular-biophysics/sa-bio-evaluate-molecular-predictors/SKILL.md) | test biological compound models on realistic held-out chemical data |
| [sa-bio-challenge-molecular-simulation-claims](../151-bio-molecular-biophysics/sa-bio-challenge-molecular-simulation-claims/SKILL.md) | separate numerical sampling evidence from biological mechanism |

## 152-bio-proteomics

| Skill | Purpose |
|---|---|
| [sa-bio-audit-mass-spectrometry-data](../152-bio-proteomics/sa-bio-audit-mass-spectrometry-data/SKILL.md) | preserve measurement meaning in proteomic and metabolomic inputs |
| [sa-bio-process-molecular-features](../152-bio-proteomics/sa-bio-process-molecular-features/SKILL.md) | construct reproducible molecular features from spectra and chromatograms |
| [sa-bio-audit-protein-identification](../152-bio-proteomics/sa-bio-audit-protein-identification/SKILL.md) | evaluate molecular identification and false-discovery claims |
| [sa-bio-estimate-protein-abundance-effects](../152-bio-proteomics/sa-bio-estimate-protein-abundance-effects/SKILL.md) | estimate biological protein changes with explicit measurement hierarchy |
| [sa-bio-integrate-proteomic-evidence](../152-bio-proteomics/sa-bio-integrate-proteomic-evidence/SKILL.md) | compare protein and other omics evidence without conflating biological layers |

## 153-bio-systems-biology

| Skill | Purpose |
|---|---|
| [sa-bio-construct-biochemical-models](../153-bio-systems-biology/sa-bio-construct-biochemical-models/SKILL.md) | translate biological reaction hypotheses into explicit dynamical models |
| [sa-bio-infer-biochemical-parameters](../153-bio-systems-biology/sa-bio-infer-biochemical-parameters/SKILL.md) | estimate identifiable biochemical parameters from imperfect observations |
| [sa-bio-analyze-biochemical-dynamics](../153-bio-systems-biology/sa-bio-analyze-biochemical-dynamics/SKILL.md) | study biological dynamical behavior with numerical and mechanistic checks |
| [sa-bio-construct-metabolic-models](../153-bio-systems-biology/sa-bio-construct-metabolic-models/SKILL.md) | define biological assumptions and constraints for metabolic analysis |
| [sa-bio-analyze-metabolic-fluxes](../153-bio-systems-biology/sa-bio-analyze-metabolic-fluxes/SKILL.md) | interpret feasible metabolic behaviors under explicit biological constraints |
| [sa-bio-test-biological-network-explanations](../153-bio-systems-biology/sa-bio-test-biological-network-explanations/SKILL.md) | challenge inferred regulatory or metabolic networks with discriminating evidence |

## 154-bio-evolution

| Skill | Purpose |
|---|---|
| [sa-bio-define-evolutionary-sampling](../154-bio-evolution/sa-bio-define-evolutionary-sampling/SKILL.md) | preserve ancestry and sampling meaning in evolutionary datasets |
| [sa-bio-compare-phylogenetic-hypotheses](../154-bio-evolution/sa-bio-compare-phylogenetic-hypotheses/SKILL.md) | evaluate evolutionary relationships with explicit sequence-model assumptions |
| [sa-bio-design-population-genetic-simulations](../154-bio-evolution/sa-bio-design-population-genetic-simulations/SKILL.md) | simulate evolutionary hypotheses with explicit demographic and mutation conventions |
| [sa-bio-audit-tree-sequence-records](../154-bio-evolution/sa-bio-audit-tree-sequence-records/SKILL.md) | preserve tree-sequence metadata and genomic interval semantics |
| [sa-bio-test-evolutionary-explanations](../154-bio-evolution/sa-bio-test-evolutionary-explanations/SKILL.md) | distinguish evolutionary mechanisms from demographic and measurement alternatives |
| [sa-bio-evaluate-evolutionary-transfer](../154-bio-evolution/sa-bio-evaluate-evolutionary-transfer/SKILL.md) | test how biological conclusions transfer across species and populations |

## 155-bio-validation-discovery

| Skill | Purpose |
|---|---|
| [sa-bio-verify-biological-reference-cases](../155-bio-validation-discovery/sa-bio-verify-biological-reference-cases/SKILL.md) | check computational methods before interpreting biological results |
| [sa-bio-challenge-biological-findings](../155-bio-validation-discovery/sa-bio-challenge-biological-findings/SKILL.md) | test favorable biological results against consequential alternative explanations |
| [sa-bio-design-orthogonal-validation](../155-bio-validation-discovery/sa-bio-design-orthogonal-validation/SKILL.md) | choose independent evidence for a biological mechanism |
| [sa-bio-replicate-biological-studies](../155-bio-validation-discovery/sa-bio-replicate-biological-studies/SKILL.md) | reproduce a biological analysis and assess independent replication |
| [sa-bio-confirm-biological-discoveries](../155-bio-validation-discovery/sa-bio-confirm-biological-discoveries/SKILL.md) | evaluate a frozen biological claim on genuinely independent evidence |
| [sa-bio-audit-biological-discovery-evidence](../155-bio-validation-discovery/sa-bio-audit-biological-discovery-evidence/SKILL.md) | match biological claims to their actual evidential support |
| [sa-bio-prioritize-biological-learning](../155-bio-validation-discovery/sa-bio-prioritize-biological-learning/SKILL.md) | choose the next research action for scientific and human value |

## 156-chem-research-design

| Skill | Purpose |
|---|---|
| [sa-chem-lead-discovery](../156-chem-research-design/sa-chem-lead-discovery/SKILL.md) | investigate a chemical question through a bounded scientific cycle |
| [sa-chem-generate-research-ideas](../156-chem-research-design/sa-chem-generate-research-ideas/SKILL.md) | develop original chemical questions with feasible refuting tests |
| [sa-chem-build-competing-chemical-mechanisms](../156-chem-research-design/sa-chem-build-competing-chemical-mechanisms/SKILL.md) | turn chemical intuition into rival quantitative explanations |
| [sa-chem-design-chemical-studies](../156-chem-research-design/sa-chem-design-chemical-studies/SKILL.md) | freeze informative chemical experiments or computational comparisons |
| [sa-chem-select-chemical-observables](../156-chem-research-design/sa-chem-select-chemical-observables/SKILL.md) | choose chemical measurements that separate mechanisms from nuisance effects |
| [sa-chem-audit-chemistry-source-support](../156-chem-research-design/sa-chem-audit-chemistry-source-support/SKILL.md) | choose documented chemical operations without overstating source coverage |

## 157-chem-identity-data

| Skill | Purpose |
|---|---|
| [sa-chem-define-chemical-systems](../157-chem-identity-data/sa-chem-define-chemical-systems/SKILL.md) | make chemical states and conditions explicit before comparison |
| [sa-chem-standardize-chemical-structures](../157-chem-identity-data/sa-chem-standardize-chemical-structures/SKILL.md) | preserve molecular identity through structure parsing and normalization |
| [sa-chem-audit-chemical-units](../157-chem-identity-data/sa-chem-audit-chemical-units/SKILL.md) | prevent unit and normalization errors in chemical comparisons |
| [sa-chem-construct-chemical-datasets](../157-chem-identity-data/sa-chem-construct-chemical-datasets/SKILL.md) | align chemical measurements with sample and condition metadata |
| [sa-chem-audit-chemical-measurement-quality](../157-chem-identity-data/sa-chem-audit-chemical-measurement-quality/SKILL.md) | separate chemical signal from calibration and preparation artifacts |
| [sa-chem-map-chemical-representations](../157-chem-identity-data/sa-chem-map-chemical-representations/SKILL.md) | test atom, topology and feature correspondence across chemical tools |

## 158-chem-quantum-chemistry

| Skill | Purpose |
|---|---|
| [sa-chem-specify-electronic-states](../158-chem-quantum-chemistry/sa-chem-specify-electronic-states/SKILL.md) | define physically consistent charge, spin and electronic-state calculations |
| [sa-chem-choose-electronic-structure-methods](../158-chem-quantum-chemistry/sa-chem-choose-electronic-structure-methods/SKILL.md) | select quantum-chemical approximations matched to the scientific claim |
| [sa-chem-compute-comparable-chemical-energies](../158-chem-quantum-chemistry/sa-chem-compute-comparable-chemical-energies/SKILL.md) | compare molecular energies under matched chemical and numerical definitions |
| [sa-chem-study-molecular-stationary-points](../158-chem-quantum-chemistry/sa-chem-study-molecular-stationary-points/SKILL.md) | distinguish optimized geometries from physically relevant stationary states |
| [sa-chem-interpret-molecular-vibrations](../158-chem-quantum-chemistry/sa-chem-interpret-molecular-vibrations/SKILL.md) | relate calculated normal modes to chemical and spectroscopic hypotheses |
| [sa-chem-study-electronic-excitations](../158-chem-quantum-chemistry/sa-chem-study-electronic-excitations/SKILL.md) | evaluate excited-state predictions with state tracking and method checks |
| [sa-chem-test-quantum-reaction-paths](../158-chem-quantum-chemistry/sa-chem-test-quantum-reaction-paths/SKILL.md) | evaluate candidate chemical pathways beyond a single barrier calculation |
| [sa-chem-assess-semiempirical-models](../158-chem-quantum-chemistry/sa-chem-assess-semiempirical-models/SKILL.md) | use approximate electronic methods within verified chemical regimes |

## 159-chem-atomistic-dynamics

| Skill | Purpose |
|---|---|
| [sa-chem-design-chemical-simulations](../159-chem-atomistic-dynamics/sa-chem-design-chemical-simulations/SKILL.md) | choose atomistic simulations that can answer a chemical question |
| [sa-chem-parameterize-chemical-models](../159-chem-atomistic-dynamics/sa-chem-parameterize-chemical-models/SKILL.md) | assign molecular interactions without losing chemical identity or validity |
| [sa-chem-verify-chemical-simulation-numerics](../159-chem-atomistic-dynamics/sa-chem-verify-chemical-simulation-numerics/SKILL.md) | separate numerical integration error from chemical-model behavior |
| [sa-chem-estimate-chemical-trajectory-observables](../159-chem-atomistic-dynamics/sa-chem-estimate-chemical-trajectory-observables/SKILL.md) | derive molecular observables with dependence-aware sampling uncertainty |
| [sa-chem-test-chemical-interaction-hypotheses](../159-chem-atomistic-dynamics/sa-chem-test-chemical-interaction-hypotheses/SKILL.md) | distinguish structural contacts from thermodynamic or kinetic interaction claims |
| [sa-chem-study-condensed-phase-chemistry](../159-chem-atomistic-dynamics/sa-chem-study-condensed-phase-chemistry/SKILL.md) | evaluate molecular organization and transport under explicit physical models |

## 160-chem-free-energy

| Skill | Purpose |
|---|---|
| [sa-chem-design-free-energy-studies](../160-chem-free-energy/sa-chem-design-free-energy-studies/SKILL.md) | define a physically meaningful free-energy calculation and comparison |
| [sa-chem-estimate-free-energy-differences](../160-chem-free-energy/sa-chem-estimate-free-energy-differences/SKILL.md) | analyze equilibrium samples with justified free-energy estimators |
| [sa-chem-audit-free-energy-corrections](../160-chem-free-energy/sa-chem-audit-free-energy-corrections/SKILL.md) | reconcile standard-state, restraint and finite-system corrections |
| [sa-chem-challenge-free-energy-sampling](../160-chem-free-energy/sa-chem-challenge-free-energy-sampling/SKILL.md) | test whether an apparent free-energy result survives consequential sampling failures |
| [sa-chem-compare-computed-chemical-affinities](../160-chem-free-energy/sa-chem-compare-computed-chemical-affinities/SKILL.md) | relate conditional free energies to experimental chemical observables |

## 161-chem-thermodynamics

| Skill | Purpose |
|---|---|
| [sa-chem-define-thermodynamic-states](../161-chem-thermodynamics/sa-chem-define-thermodynamic-states/SKILL.md) | make chemical equilibrium and property comparisons physically comparable |
| [sa-chem-model-chemical-phase-equilibria](../161-chem-thermodynamics/sa-chem-model-chemical-phase-equilibria/SKILL.md) | study phase behavior with explicit model and stability assumptions |
| [sa-chem-evaluate-chemical-property-models](../161-chem-thermodynamics/sa-chem-evaluate-chemical-property-models/SKILL.md) | calculate chemical properties with transparent provenance and validity ranges |
| [sa-chem-study-chemical-speciation](../161-chem-thermodynamics/sa-chem-study-chemical-speciation/SKILL.md) | evaluate how coupled equilibria change chemical state and observables |
| [sa-chem-audit-thermodynamic-consistency](../161-chem-thermodynamics/sa-chem-audit-thermodynamic-consistency/SKILL.md) | check chemical free-energy ledgers and cycles under compatible conventions |
| [sa-chem-infer-chemical-thermodynamic-parameters](../161-chem-thermodynamics/sa-chem-infer-chemical-thermodynamic-parameters/SKILL.md) | estimate thermodynamic quantities without hiding model or measurement nonidentification |

## 162-chem-kinetics-mechanisms

| Skill | Purpose |
|---|---|
| [sa-chem-construct-chemical-kinetic-models](../162-chem-kinetics-mechanisms/sa-chem-construct-chemical-kinetic-models/SKILL.md) | translate reaction hypotheses into balanced and testable kinetic models |
| [sa-chem-infer-chemical-rate-parameters](../162-chem-kinetics-mechanisms/sa-chem-infer-chemical-rate-parameters/SKILL.md) | estimate identifiable kinetic quantities from chemical measurements |
| [sa-chem-separate-reaction-and-transport](../162-chem-kinetics-mechanisms/sa-chem-separate-reaction-and-transport/SKILL.md) | test whether observed chemical rates reflect intrinsic kinetics or transport |
| [sa-chem-test-catalytic-mechanisms](../162-chem-kinetics-mechanisms/sa-chem-test-catalytic-mechanisms/SKILL.md) | evaluate catalytic explanations beyond activity or fitted rate trends |
| [sa-chem-analyze-chemical-reactor-models](../162-chem-kinetics-mechanisms/sa-chem-analyze-chemical-reactor-models/SKILL.md) | interpret reactor predictions with explicit conservation and boundary assumptions |
| [sa-chem-challenge-kinetic-explanations](../162-chem-kinetics-mechanisms/sa-chem-challenge-kinetic-explanations/SKILL.md) | test favored reaction mechanisms against consequential model alternatives |

## 163-chem-materials-chemistry

| Skill | Purpose |
|---|---|
| [sa-chem-define-crystalline-chemical-models](../163-chem-materials-chemistry/sa-chem-define-crystalline-chemical-models/SKILL.md) | preserve composition and symmetry meaning in solid-state studies |
| [sa-chem-study-solid-state-electronic-structure](../163-chem-materials-chemistry/sa-chem-study-solid-state-electronic-structure/SKILL.md) | compare periodic chemical predictions with matched numerical and physical assumptions |
| [sa-chem-compare-material-phase-stability](../163-chem-materials-chemistry/sa-chem-compare-material-phase-stability/SKILL.md) | evaluate chemical phase preferences with consistent reference and thermodynamic models |
| [sa-chem-study-lattice-vibrations](../163-chem-materials-chemistry/sa-chem-study-lattice-vibrations/SKILL.md) | interpret solid-state vibrational predictions with controlled numerical error |
| [sa-chem-interpret-chemical-diffraction](../163-chem-materials-chemistry/sa-chem-interpret-chemical-diffraction/SKILL.md) | evaluate structural hypotheses using calibrated diffraction and refinement |
| [sa-chem-study-chemical-interfaces](../163-chem-materials-chemistry/sa-chem-study-chemical-interfaces/SKILL.md) | test interfacial chemical hypotheses under explicit boundary and state assumptions |

## 164-chem-analytical-chemistry

| Skill | Purpose |
|---|---|
| [sa-chem-process-chemical-spectra](../164-chem-analytical-chemistry/sa-chem-process-chemical-spectra/SKILL.md) | preserve quantitative meaning through spectral processing |
| [sa-chem-interpret-nmr-evidence](../164-chem-analytical-chemistry/sa-chem-interpret-nmr-evidence/SKILL.md) | compare chemical structural hypotheses using calibrated NMR observations |
| [sa-chem-interpret-mass-spectra](../164-chem-analytical-chemistry/sa-chem-interpret-mass-spectra/SKILL.md) | evaluate molecular identification from mass-spectrometric evidence |
| [sa-chem-quantify-chemical-analytes](../164-chem-analytical-chemistry/sa-chem-quantify-chemical-analytes/SKILL.md) | estimate chemical abundance with valid calibration and uncertainty |
| [sa-chem-compare-chemical-structure-hypotheses](../164-chem-analytical-chemistry/sa-chem-compare-chemical-structure-hypotheses/SKILL.md) | combine independent chemical evidence without overstating structural certainty |
| [sa-chem-challenge-analytical-discoveries](../164-chem-analytical-chemistry/sa-chem-challenge-analytical-discoveries/SKILL.md) | test whether an apparent chemical signal survives measurement and selection alternatives |

## 165-chem-electrochemistry

| Skill | Purpose |
|---|---|
| [sa-chem-define-electrochemical-conventions](../165-chem-electrochemistry/sa-chem-define-electrochemical-conventions/SKILL.md) | preserve physical meaning in electrochemical measurements and models |
| [sa-chem-interpret-electrochemical-impedance](../165-chem-electrochemistry/sa-chem-interpret-electrochemical-impedance/SKILL.md) | evaluate EIS models with calibrated data and identifiable physical claims |
| [sa-chem-study-battery-models](../165-chem-electrochemistry/sa-chem-study-battery-models/SKILL.md) | evaluate battery predictions under explicit electrochemical and thermal assumptions |
| [sa-chem-infer-electrochemical-parameters](../165-chem-electrochemistry/sa-chem-infer-electrochemical-parameters/SKILL.md) | estimate identifiable electrochemical quantities from controlled observations |
| [sa-chem-test-electrochemical-mechanisms](../165-chem-electrochemistry/sa-chem-test-electrochemical-mechanisms/SKILL.md) | distinguish electrochemical explanations from transport and measurement artifacts |

## 166-chem-chemical-learning

| Skill | Purpose |
|---|---|
| [sa-chem-build-chemical-predictors](../166-chem-chemical-learning/sa-chem-build-chemical-predictors/SKILL.md) | develop predictive models with chemically meaningful targets and controls |
| [sa-chem-evaluate-chemical-generalization](../166-chem-chemical-learning/sa-chem-evaluate-chemical-generalization/SKILL.md) | test chemical models on genuinely new compounds and conditions |
| [sa-chem-design-chemical-optimization](../166-chem-chemical-learning/sa-chem-design-chemical-optimization/SKILL.md) | select informative chemical experiments under explicit objectives and constraints |
| [sa-chem-challenge-chemical-model-explanations](../166-chem-chemical-learning/sa-chem-challenge-chemical-model-explanations/SKILL.md) | test whether predictive chemical features support an explanatory claim |
| [sa-chem-evaluate-chemical-candidate-impact](../166-chem-chemical-learning/sa-chem-evaluate-chemical-candidate-impact/SKILL.md) | compare chemical candidates using measured usefulness and human/environmental consequences |

## 167-chem-validation-discovery

| Skill | Purpose |
|---|---|
| [sa-chem-verify-chemical-reference-cases](../167-chem-validation-discovery/sa-chem-verify-chemical-reference-cases/SKILL.md) | check calculations and chemical data operations before interpreting results |
| [sa-chem-challenge-chemical-findings](../167-chem-validation-discovery/sa-chem-challenge-chemical-findings/SKILL.md) | test favorable chemical results against consequential competing explanations |
| [sa-chem-design-orthogonal-chemical-validation](../167-chem-validation-discovery/sa-chem-design-orthogonal-chemical-validation/SKILL.md) | choose independent evidence for chemical identity, properties or mechanisms |
| [sa-chem-replicate-chemical-studies](../167-chem-validation-discovery/sa-chem-replicate-chemical-studies/SKILL.md) | reproduce chemical analyses and assess independent experimental replication |
| [sa-chem-confirm-chemical-discoveries](../167-chem-validation-discovery/sa-chem-confirm-chemical-discoveries/SKILL.md) | evaluate a frozen chemical claim on genuinely independent evidence |
| [sa-chem-audit-chemical-discovery-evidence](../167-chem-validation-discovery/sa-chem-audit-chemical-discovery-evidence/SKILL.md) | match chemical discovery claims to their actual evidence and next research value |

## 168-ml-gpu-kernels

| Skill | Purpose |
|---|---|
| [sa-develop-cuda-python-kernels](../168-ml-gpu-kernels/sa-develop-cuda-python-kernels/SKILL.md) | develop and validate a bounded CUDA kernel experiment |
| [sa-accelerate-array-computations](../168-ml-gpu-kernels/sa-accelerate-array-computations/SKILL.md) | test whether CuPy array operations improve a numerical workload |
| [sa-compile-numerical-python](../168-ml-gpu-kernels/sa-compile-numerical-python/SKILL.md) | evaluate Numba compilation and CPU parallelism for a numerical method |
| [sa-deploy-openvino-models](../168-ml-gpu-kernels/sa-deploy-openvino-models/SKILL.md) | evaluate an OpenVINO deployment under matched accuracy and resource requirements |
| [sa-develop-triton-kernels](../168-ml-gpu-kernels/sa-develop-triton-kernels/SKILL.md) | derive, validate and benchmark Triton kernels for measured research bottlenecks |

## 169-ml-tabular-time-series

| Skill | Purpose |
|---|---|
| [sa-model-tabular-data-catboost](../169-ml-tabular-time-series/sa-model-tabular-data-catboost/SKILL.md) | test tabular prediction hypotheses with CatBoost |
| [sa-study-class-imbalance](../169-ml-tabular-time-series/sa-study-class-imbalance/SKILL.md) | compare imbalance treatments without changing the evaluation population |
| [sa-forecast-with-sktime](../169-ml-tabular-time-series/sa-forecast-with-sktime/SKILL.md) | compare time-series explanations through leakage-safe forecasting experiments |
| [sa-compare-boosted-tree-models](../169-ml-tabular-time-series/sa-compare-boosted-tree-models/SKILL.md) | compare XGBoost and LightGBM under leakage-aware tabular or ranking protocols |
| [sa-study-streaming-learners](../169-ml-tabular-time-series/sa-study-streaming-learners/SKILL.md) | evaluate online learning and drift adaptation with River |
| [sa-calibrate-anomaly-alerts](../169-ml-tabular-time-series/sa-calibrate-anomaly-alerts/SKILL.md) | evaluate PyOD score thresholding under explicit alert costs and contamination assumptions |

## 170-ml-vision-processing

| Skill | Purpose |
|---|---|
| [sa-augment-visual-evidence](../170-ml-vision-processing/sa-augment-visual-evidence/SKILL.md) | test visual augmentation while preserving annotation and scientific meaning |
| [sa-study-differentiable-vision](../170-ml-vision-processing/sa-study-differentiable-vision/SKILL.md) | test geometric or image-processing hypotheses with Kornia |
| [sa-train-detection-models](../170-ml-vision-processing/sa-train-detection-models/SKILL.md) | compare object-detection or instance-segmentation hypotheses with MMDetection |

## 171-ml-language-modeling

| Skill | Purpose |
|---|---|
| [sa-extract-linguistic-evidence](../171-ml-language-modeling/sa-extract-linguistic-evidence/SKILL.md) | build and validate a spaCy extraction or linguistic annotation pipeline |
| [sa-study-semantic-corpora](../171-ml-language-modeling/sa-study-semantic-corpora/SKILL.md) | compare topic or semantic-representation hypotheses with Gensim |

## 172-ml-control-learning

| Skill | Purpose |
|---|---|
| [sa-specify-gymnasium-experiments](../172-ml-control-learning/sa-specify-gymnasium-experiments/SKILL.md) | define and verify an RL environment contract with Gymnasium |
| [sa-study-control-baselines](../172-ml-control-learning/sa-study-control-baselines/SKILL.md) | compare documented RL baselines with Stable-Baselines3 |
| [sa-build-torchrl-learning-loops](../172-ml-control-learning/sa-build-torchrl-learning-loops/SKILL.md) | construct and verify a TorchRL learning loop with explicit trajectory semantics |
| [sa-scale-rllib-experiments](../172-ml-control-learning/sa-scale-rllib-experiments/SKILL.md) | test RLlib scaling without changing the learning experiment |

## 173-ml-probabilistic-design

| Skill | Purpose |
|---|---|
| [sa-model-probability-pyro](../173-ml-probabilistic-design/sa-model-probability-pyro/SKILL.md) | compare probabilistic explanations using Pyro |
| [sa-model-probability-numpyro](../173-ml-probabilistic-design/sa-model-probability-numpyro/SKILL.md) | fit and challenge probabilistic models with NumPyro and JAX |
| [sa-study-gaussian-processes](../173-ml-probabilistic-design/sa-study-gaussian-processes/SKILL.md) | test function and uncertainty assumptions with GPyTorch |
| [sa-design-bayesian-experiments](../173-ml-probabilistic-design/sa-design-bayesian-experiments/SKILL.md) | select informative feasible experiments with BoTorch |
| [sa-calibrate-prediction-sets](../173-ml-probabilistic-design/sa-calibrate-prediction-sets/SKILL.md) | evaluate conformal prediction coverage and efficiency with MAPIE |

## 174-journal-manuscript-writing

| Skill | Purpose |
|---|---|
| [sa-plan-journal-manuscripts](../174-journal-manuscript-writing/sa-plan-journal-manuscripts/SKILL.md) | coordinate an evidence-preserving journal manuscript from verified journal rules |
| [sa-verify-journal-requirements](../174-journal-manuscript-writing/sa-verify-journal-requirements/SKILL.md) | establish current journal scope, author rules, templates and submission requirements |
| [sa-map-manuscript-evidence](../174-journal-manuscript-writing/sa-map-manuscript-evidence/SKILL.md) | trace manuscript claims and every scientific number to existing tables, figures or appendix results |
| [sa-study-journal-writing-style](../174-journal-manuscript-writing/sa-study-journal-writing-style/SKILL.md) | derive writing conventions from recent relevant papers in the target journal |
| [sa-write-journal-front-matter](../174-journal-manuscript-writing/sa-write-journal-front-matter/SKILL.md) | write an evidence-faithful title, abstract and keywords for a named journal |
| [sa-write-journal-introductions](../174-journal-manuscript-writing/sa-write-journal-introductions/SKILL.md) | frame an unchanged study and its contributions for the target journal readership |
| [sa-write-journal-related-work](../174-journal-manuscript-writing/sa-write-journal-related-work/SKILL.md) | synthesize relevant verified literature around the manuscript question and journal conventions |
| [sa-write-journal-methods](../174-journal-manuscript-writing/sa-write-journal-methods/SKILL.md) | explain performed methods and experimental procedures without modifying the research |
| [sa-write-journal-results](../174-journal-manuscript-writing/sa-write-journal-results/SKILL.md) | report verified positive, negative and inconclusive findings once with their exact evidence |
| [sa-write-journal-discussions](../174-journal-manuscript-writing/sa-write-journal-discussions/SKILL.md) | interpret existing findings and negative outcomes without inventing mechanisms or changing conclusions |
| [sa-write-journal-conclusions](../174-journal-manuscript-writing/sa-write-journal-conclusions/SKILL.md) | state the unchanged study's supported answer and implications without new results or inflated claims |
| [sa-prepare-journal-figures-tables](../174-journal-manuscript-writing/sa-prepare-journal-figures-tables/SKILL.md) | format existing scientific figures, tables, captions and notation to journal rules |
| [sa-verify-journal-references](../174-journal-manuscript-writing/sa-verify-journal-references/SKILL.md) | verify manuscript citations and format references for the actual journal |
| [sa-prepare-journal-submissions](../174-journal-manuscript-writing/sa-prepare-journal-submissions/SKILL.md) | prepare journal-specific declarations, ancillary documents and submission fields from confirmed facts |
| [sa-revise-journal-manuscripts](../174-journal-manuscript-writing/sa-revise-journal-manuscripts/SKILL.md) | revise prose and reviewer responses while preserving evidence and meeting journal requirements |

## 175-simulated-peer-review

| Skill | Purpose |
|---|---|
| [sa-simulate-peer-review](../175-simulated-peer-review/sa-simulate-peer-review/SKILL.md) | coordinate a bounded, evidence-grounded peer-review rehearsal |
| [sa-calibrate-peer-review-criteria](../175-simulated-peer-review/sa-calibrate-peer-review-criteria/SKILL.md) | establish venue-specific scientific and editorial criteria before simulating reviews |
| [sa-simulate-editorial-desk-check](../175-simulated-peer-review/sa-simulate-editorial-desk-check/SKILL.md) | assess scope, basic completeness and visible claim-evidence alignment before simulated external review |
| [sa-design-independent-review-panels](../175-simulated-peer-review/sa-design-independent-review-panels/SKILL.md) | prepare isolated reviewer packets with complementary expertise and auditable access boundaries |
| [sa-review-manuscript-claims](../175-simulated-peer-review/sa-review-manuscript-claims/SKILL.md) | audit whether manuscript claims are supported by their actual evidence and scope |
| [sa-review-theory-and-proofs](../175-simulated-peer-review/sa-review-theory-and-proofs/SKILL.md) | assess mathematical claims, assumptions and proof-to-application correspondence |
| [sa-review-methods-and-statistics](../175-simulated-peer-review/sa-review-methods-and-statistics/SKILL.md) | assess design, inference and statistical reporting against the manuscript's actual claims |
| [sa-review-computational-reproducibility](../175-simulated-peer-review/sa-review-computational-reproducibility/SKILL.md) | assess whether code, data and reported computations support reproducibility claims |
| [sa-review-literature-syntheses](../175-simulated-peer-review/sa-review-literature-syntheses/SKILL.md) | evaluate review articles and evidence syntheses using article-appropriate criteria |
| [sa-write-evidence-based-referee-reports](../175-simulated-peer-review/sa-write-evidence-based-referee-reports/SKILL.md) | produce concise simulated referee reports with traceable comments and proportionate recommendations |
| [sa-synthesize-editorial-decisions](../175-simulated-peer-review/sa-synthesize-editorial-decisions/SKILL.md) | weigh simulated reviewer arguments and manuscript evidence into a reasoned editorial outcome |
| [sa-prepare-peer-review-responses](../175-simulated-peer-review/sa-prepare-peer-review-responses/SKILL.md) | answer review comments with existing evidence and actual revisions without inventing work |
| [sa-audit-peer-review-revisions](../175-simulated-peer-review/sa-audit-peer-review-revisions/SKILL.md) | verify issue resolution across review rounds and close a bounded simulation honestly |
| [sa-adjudicate-review-disagreements](../175-simulated-peer-review/sa-adjudicate-review-disagreements/SKILL.md) | resolve conflicting review arguments through evidence and controlled cross-commenting |

## 176-poem-research-design

| Skill | Purpose |
|---|---|
| [sa-poem-lead-optical-research](../176-poem-research-design/sa-poem-lead-optical-research/SKILL.md) | lead optical and electromagnetic research |
| [sa-poem-generate-research-directions](../176-poem-research-design/sa-poem-generate-research-directions/SKILL.md) | generate optical research directions |
| [sa-poem-compare-model-hierarchies](../176-poem-research-design/sa-poem-compare-model-hierarchies/SKILL.md) | compare optical model hierarchies |
| [sa-poem-pose-optical-inverse-problems](../176-poem-research-design/sa-poem-pose-optical-inverse-problems/SKILL.md) | pose identifiable optical inverse problems |
| [sa-poem-plan-optical-compute](../176-poem-research-design/sa-poem-plan-optical-compute/SKILL.md) | plan optical compute and measurement budgets |
| [sa-poem-design-optical-discriminants](../176-poem-research-design/sa-poem-design-optical-discriminants/SKILL.md) | design discriminating optical measurements |

## 177-poem-materials-conventions

| Skill | Purpose |
|---|---|
| [sa-poem-audit-units-and-phasors](../177-poem-materials-conventions/sa-poem-audit-units-and-phasors/SKILL.md) | audit electromagnetic units and phasors |
| [sa-poem-curate-optical-constants](../177-poem-materials-conventions/sa-poem-curate-optical-constants/SKILL.md) | curate optical material constants |
| [sa-poem-fit-causal-dispersion](../177-poem-materials-conventions/sa-poem-fit-causal-dispersion/SKILL.md) | fit and challenge optical dispersion models |
| [sa-poem-align-polarization-conventions](../177-poem-materials-conventions/sa-poem-align-polarization-conventions/SKILL.md) | align polarization and coordinate conventions |
| [sa-poem-normalize-optical-modes](../177-poem-materials-conventions/sa-poem-normalize-optical-modes/SKILL.md) | normalize optical modes and ports |
| [sa-poem-extract-mode-area-dispersion](../177-poem-materials-conventions/sa-poem-extract-mode-area-dispersion/SKILL.md) | extract mode area and waveguide dispersion |

## 178-poem-electromagnetic-devices

| Skill | Purpose |
|---|---|
| [sa-poem-resolve-waveguide-modes](../178-poem-electromagnetic-devices/sa-poem-resolve-waveguide-modes/SKILL.md) | resolve waveguide eigenmodes |
| [sa-poem-extract-cavity-resonances](../178-poem-electromagnetic-devices/sa-poem-extract-cavity-resonances/SKILL.md) | extract cavity resonances and decay |
| [sa-poem-measure-mode-conversion](../178-poem-electromagnetic-devices/sa-poem-measure-mode-conversion/SKILL.md) | measure optical mode conversion |
| [sa-poem-interpret-band-and-radiation-data](../178-poem-electromagnetic-devices/sa-poem-interpret-band-and-radiation-data/SKILL.md) | interpret photonic bands and radiation data |
| [sa-poem-study-periodic-diffraction](../178-poem-electromagnetic-devices/sa-poem-study-periodic-diffraction/SKILL.md) | study periodic diffraction and metasurfaces |
| [sa-poem-audit-optical-power-budgets](../178-poem-electromagnetic-devices/sa-poem-audit-optical-power-budgets/SKILL.md) | audit optical power and passivity budgets |
| [sa-poem-challenge-sources-and-boundaries](../178-poem-electromagnetic-devices/sa-poem-challenge-sources-and-boundaries/SKILL.md) | challenge electromagnetic sources and boundaries |
| [sa-poem-compare-field-discretizations](../178-poem-electromagnetic-devices/sa-poem-compare-field-discretizations/SKILL.md) | compare electromagnetic field discretizations |

## 179-poem-photonic-chips

| Skill | Purpose |
|---|---|
| [sa-poem-build-parameterized-photonic-layouts](../179-poem-photonic-chips/sa-poem-build-parameterized-photonic-layouts/SKILL.md) | build parameterized photonic layouts |
| [sa-poem-verify-chip-connectivity](../179-poem-photonic-chips/sa-poem-verify-chip-connectivity/SKILL.md) | verify photonic chip connectivity |
| [sa-poem-simulate-compact-optical-circuits](../179-poem-photonic-chips/sa-poem-simulate-compact-optical-circuits/SKILL.md) | simulate compact photonic circuits |
| [sa-poem-study-chip-process-variation](../179-poem-photonic-chips/sa-poem-study-chip-process-variation/SKILL.md) | study chip process and wavelength variation |
| [sa-poem-model-multimode-circuit-interfaces](../179-poem-photonic-chips/sa-poem-model-multimode-circuit-interfaces/SKILL.md) | model multimode circuit interfaces |
| [sa-poem-audit-mask-geometry-precision](../179-poem-photonic-chips/sa-poem-audit-mask-geometry-precision/SKILL.md) | audit mask geometry and design-rule checks |
| [sa-poem-audit-optical-software-interfaces](../179-poem-photonic-chips/sa-poem-audit-optical-software-interfaces/SKILL.md) | audit commercial optical software interfaces |

## 180-poem-imaging-wavefronts

| Skill | Purpose |
|---|---|
| [sa-poem-design-wave-optics-sampling](../180-poem-imaging-wavefronts/sa-poem-design-wave-optics-sampling/SKILL.md) | design wave-optics sampling and propagation |
| [sa-poem-study-beam-shaping-controls](../180-poem-imaging-wavefronts/sa-poem-study-beam-shaping-controls/SKILL.md) | study beam shaping with controlled references |
| [sa-poem-study-vector-coherence-effects](../180-poem-imaging-wavefronts/sa-poem-study-vector-coherence-effects/SKILL.md) | study vector and coherence effects in imaging |
| [sa-poem-reconstruct-wavefront-aberrations](../180-poem-imaging-wavefronts/sa-poem-reconstruct-wavefront-aberrations/SKILL.md) | reconstruct and test wavefront aberrations |
| [sa-poem-interpret-psf-and-transfer-functions](../180-poem-imaging-wavefronts/sa-poem-interpret-psf-and-transfer-functions/SKILL.md) | interpret PSFs and optical transfer functions |
| [sa-poem-simulate-turbulent-wavefronts](../180-poem-imaging-wavefronts/sa-poem-simulate-turbulent-wavefronts/SKILL.md) | simulate and challenge turbulent wavefronts |
| [sa-poem-connect-ray-and-wave-models](../180-poem-imaging-wavefronts/sa-poem-connect-ray-and-wave-models/SKILL.md) | connect ray and wave optical models |

## 181-poem-scattering-polarization

| Skill | Purpose |
|---|---|
| [sa-poem-validate-particle-scattering](../181-poem-scattering-polarization/sa-poem-validate-particle-scattering/SKILL.md) | validate particle-scattering predictions |
| [sa-poem-compare-layered-optical-stacks](../181-poem-scattering-polarization/sa-poem-compare-layered-optical-stacks/SKILL.md) | compare layered optical stacks |
| [sa-poem-study-multiple-particle-scattering](../181-poem-scattering-polarization/sa-poem-study-multiple-particle-scattering/SKILL.md) | study multiple-particle and layered scattering |
| [sa-poem-study-anisotropic-optical-stacks](../181-poem-scattering-polarization/sa-poem-study-anisotropic-optical-stacks/SKILL.md) | study anisotropic and birefringent stacks |
| [sa-poem-design-polarization-tomography](../181-poem-scattering-polarization/sa-poem-design-polarization-tomography/SKILL.md) | design polarization and optical-element tomography |
| [sa-poem-infer-materials-from-optical-data](../181-poem-scattering-polarization/sa-poem-infer-materials-from-optical-data/SKILL.md) | infer material parameters from optical data |

## 182-poem-fibers-nonlinear-optics

| Skill | Purpose |
|---|---|
| [sa-poem-formulate-pulse-propagation](../182-poem-fibers-nonlinear-optics/sa-poem-formulate-pulse-propagation/SKILL.md) | formulate nonlinear pulse propagation studies |
| [sa-poem-validate-soliton-supercontinuum-models](../182-poem-fibers-nonlinear-optics/sa-poem-validate-soliton-supercontinuum-models/SKILL.md) | validate soliton and supercontinuum models |
| [sa-poem-track-mode-dependent-pulse-dispersion](../182-poem-fibers-nonlinear-optics/sa-poem-track-mode-dependent-pulse-dispersion/SKILL.md) | track mode-dependent pulse dispersion |
| [sa-poem-study-fiber-amplifiers](../182-poem-fibers-nonlinear-optics/sa-poem-study-fiber-amplifiers/SKILL.md) | study fiber amplification and gain dynamics |
| [sa-poem-evaluate-optical-link-dsp](../182-poem-fibers-nonlinear-optics/sa-poem-evaluate-optical-link-dsp/SKILL.md) | evaluate optical-link models and receiver DSP |
| [sa-poem-discriminate-nonlinear-mechanisms](../182-poem-fibers-nonlinear-optics/sa-poem-discriminate-nonlinear-mechanisms/SKILL.md) | discriminate nonlinear optical mechanisms |

## 183-poem-quantum-optics

| Skill | Purpose |
|---|---|
| [sa-poem-model-open-optical-dynamics](../183-poem-quantum-optics/sa-poem-model-open-optical-dynamics/SKILL.md) | model open quantum-optical dynamics |
| [sa-poem-study-gaussian-optical-states](../183-poem-quantum-optics/sa-poem-study-gaussian-optical-states/SKILL.md) | study multimode Gaussian optical states |
| [sa-poem-sample-linear-optical-circuits](../183-poem-quantum-optics/sa-poem-sample-linear-optical-circuits/SKILL.md) | sample linear-optical quantum circuits |
| [sa-poem-test-photon-loss-and-distinguishability](../183-poem-quantum-optics/sa-poem-test-photon-loss-and-distinguishability/SKILL.md) | test photon loss and distinguishability models |
| [sa-poem-audit-photonic-state-truncation](../183-poem-quantum-optics/sa-poem-audit-photonic-state-truncation/SKILL.md) | audit photonic state truncation and probabilities |
| [sa-poem-compare-classical-quantum-optical-models](../183-poem-quantum-optics/sa-poem-compare-classical-quantum-optical-models/SKILL.md) | compare classical and quantum optical models |

## 184-poem-measurement-automation

| Skill | Purpose |
|---|---|
| [sa-poem-bind-instruments-to-study-records](../184-poem-measurement-automation/sa-poem-bind-instruments-to-study-records/SKILL.md) | bind optical instruments to study records |
| [sa-poem-characterize-optical-spectrum-measurements](../184-poem-measurement-automation/sa-poem-characterize-optical-spectrum-measurements/SKILL.md) | characterize optical spectrum measurements |
| [sa-poem-calibrate-camera-and-motion-acquisition](../184-poem-measurement-automation/sa-poem-calibrate-camera-and-motion-acquisition/SKILL.md) | calibrate camera and motion acquisition |
| [sa-poem-interpret-photon-timing-records](../184-poem-measurement-automation/sa-poem-interpret-photon-timing-records/SKILL.md) | interpret photon timing records |
| [sa-poem-audit-photon-correlations](../184-poem-measurement-automation/sa-poem-audit-photon-correlations/SKILL.md) | audit photon-correlation measurements |
| [sa-poem-reconstruct-photon-counting-images](../184-poem-measurement-automation/sa-poem-reconstruct-photon-counting-images/SKILL.md) | reconstruct time-resolved photon images |

## 185-poem-validation-discovery

| Skill | Purpose |
|---|---|
| [sa-poem-cross-check-optical-models](../185-poem-validation-discovery/sa-poem-cross-check-optical-models/SKILL.md) | cross-check optical models and analytic limits |
| [sa-poem-validate-optical-gradients](../185-poem-validation-discovery/sa-poem-validate-optical-gradients/SKILL.md) | validate optical sensitivities and adjoints |
| [sa-poem-optimize-and-confirm-optical-designs](../185-poem-validation-discovery/sa-poem-optimize-and-confirm-optical-designs/SKILL.md) | optimize and confirm optical designs |
| [sa-poem-challenge-fabrication-and-alignment](../185-poem-validation-discovery/sa-poem-challenge-fabrication-and-alignment/SKILL.md) | challenge fabrication and alignment robustness |
| [sa-poem-rank-optical-discovery-candidates](../185-poem-validation-discovery/sa-poem-rank-optical-discovery-candidates/SKILL.md) | rank optical discovery candidates |
| [sa-poem-close-optical-claim-evidence-records](../185-poem-validation-discovery/sa-poem-close-optical-claim-evidence-records/SKILL.md) | close optical claim and evidence records |
