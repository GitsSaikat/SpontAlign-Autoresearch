# Migration from the supplied seed

All categories are retained verbatim. All 98 existing skills were renamed and rewritten; none was classified as obsolete without evidence.
The 2.0.0 AI/ML baseline added two skills per category, totaling 144. Release 2.1.0 adds 35 QML skills across seven additional categories, totaling 179; all prior names and paths remain valid.
Category folders use zero-padded three-digit prefixes (`000` through `185`) so repository listings sort numerically. Old category folders and historical skill paths remain migration aliases; replace external hard-coded paths with the padded paths shown below.

Old name/folder/path aliases select the new skill in the CLI. Old physical directories are not compatibility shims. Replace external hard-coded file paths using the table below. Existing installations are not automatically migrated: install the new names alongside them, inspect local changes, then disable old copies through their original manager. No alias can guarantee compatibility with undocumented direct imports of the old CLI internals.

| Old name | Old path | New name | New path |
|---|---|---|---|
| `autoresearch` | `0-autoresearch-skill` | `sa-lead-research` | `000-autoresearch-skill/sa-lead-research` |
| `implementing-llms-litgpt` | `01-model-architecture/litgpt` | `sa-train-litgpt` | `001-model-architecture/sa-train-litgpt` |
| `mamba-architecture` | `01-model-architecture/mamba` | `sa-build-mamba` | `001-model-architecture/sa-build-mamba` |
| `nanogpt` | `01-model-architecture/nanogpt` | `sa-experiment-nanogpt` | `001-model-architecture/sa-experiment-nanogpt` |
| `rwkv-architecture` | `01-model-architecture/rwkv` | `sa-build-rwkv` | `001-model-architecture/sa-build-rwkv` |
| `distributed-llm-pretraining-torchtitan` | `01-model-architecture/torchtitan` | `sa-pretrain-torchtitan` | `001-model-architecture/sa-pretrain-torchtitan` |
| `huggingface-tokenizers` | `02-tokenization/huggingface-tokenizers` | `sa-train-hf-tokenizer` | `002-tokenization/sa-train-hf-tokenizer` |
| `sentencepiece` | `02-tokenization/sentencepiece` | `sa-train-sentencepiece` | `002-tokenization/sa-train-sentencepiece` |
| `axolotl` | `03-fine-tuning/axolotl` | `sa-finetune-axolotl` | `003-fine-tuning/sa-finetune-axolotl` |
| `llama-factory` | `03-fine-tuning/llama-factory` | `sa-finetune-llamafactory` | `003-fine-tuning/sa-finetune-llamafactory` |
| `peft-fine-tuning` | `03-fine-tuning/peft` | `sa-adapt-model-peft` | `003-fine-tuning/sa-adapt-model-peft` |
| `unsloth` | `03-fine-tuning/unsloth` | `sa-finetune-unsloth` | `003-fine-tuning/sa-finetune-unsloth` |
| `nnsight-remote-interpretability` | `04-mechanistic-interpretability/nnsight` | `sa-trace-model-nnsight` | `004-mechanistic-interpretability/sa-trace-model-nnsight` |
| `pyvene-interventions` | `04-mechanistic-interpretability/pyvene` | `sa-intervene-pyvene` | `004-mechanistic-interpretability/sa-intervene-pyvene` |
| `sparse-autoencoder-training` | `04-mechanistic-interpretability/saelens` | `sa-analyze-sparse-features` | `004-mechanistic-interpretability/sa-analyze-sparse-features` |
| `transformer-lens-interpretability` | `04-mechanistic-interpretability/transformer-lens` | `sa-inspect-transformerlens` | `004-mechanistic-interpretability/sa-inspect-transformerlens` |
| `nemo-curator` | `05-data-processing/nemo-curator` | `sa-curate-nemo` | `005-data-processing/sa-curate-nemo` |
| `ray-data` | `05-data-processing/ray-data` | `sa-process-ray-data` | `005-data-processing/sa-process-ray-data` |
| `grpo-rl-training` | `06-post-training/grpo-rl-training` | `sa-train-grpo` | `006-post-training/sa-train-grpo` |
| `miles-rl-training` | `06-post-training/miles` | `sa-train-miles` | `006-post-training/sa-train-miles` |
| `openrlhf-training` | `06-post-training/openrlhf` | `sa-train-openrlhf` | `006-post-training/sa-train-openrlhf` |
| `simpo-training` | `06-post-training/simpo` | `sa-train-simpo` | `006-post-training/sa-train-simpo` |
| `slime-rl-training` | `06-post-training/slime` | `sa-train-slime` | `006-post-training/sa-train-slime` |
| `torchforge-rl-training` | `06-post-training/torchforge` | `sa-train-torchforge` | `006-post-training/sa-train-torchforge` |
| `fine-tuning-with-trl` | `06-post-training/trl-fine-tuning` | `sa-train-trl` | `006-post-training/sa-train-trl` |
| `verl-rl-training` | `06-post-training/verl` | `sa-train-verl` | `006-post-training/sa-train-verl` |
| `constitutional-ai` | `07-safety-alignment/constitutional-ai` | `sa-design-constitutional-feedback` | `007-safety-alignment/sa-design-constitutional-feedback` |
| `llamaguard` | `07-safety-alignment/llamaguard` | `sa-evaluate-llamaguard` | `007-safety-alignment/sa-evaluate-llamaguard` |
| `nemo-guardrails` | `07-safety-alignment/nemo-guardrails` | `sa-configure-nemo-rails` | `007-safety-alignment/sa-configure-nemo-rails` |
| `prompt-guard` | `07-safety-alignment/prompt-guard` | `sa-detect-prompt-injection` | `007-safety-alignment/sa-detect-prompt-injection` |
| `huggingface-accelerate` | `08-distributed-training/accelerate` | `sa-distribute-accelerate` | `008-distributed-training/sa-distribute-accelerate` |
| `deepspeed` | `08-distributed-training/deepspeed` | `sa-scale-deepspeed` | `008-distributed-training/sa-scale-deepspeed` |
| `training-llms-megatron` | `08-distributed-training/megatron-core` | `sa-scale-megatron` | `008-distributed-training/sa-scale-megatron` |
| `pytorch-fsdp2` | `08-distributed-training/pytorch-fsdp2` | `sa-shard-pytorch-fsdp2` | `008-distributed-training/sa-shard-pytorch-fsdp2` |
| `pytorch-lightning` | `08-distributed-training/pytorch-lightning` | `sa-train-lightning` | `008-distributed-training/sa-train-lightning` |
| `ray-train` | `08-distributed-training/ray-train` | `sa-lead-ray-train` | `008-distributed-training/sa-lead-ray-train` |
| `lambda-labs-gpu-cloud` | `09-infrastructure/lambda-labs` | `sa-provision-lambda` | `009-infrastructure/sa-provision-lambda` |
| `modal-serverless-gpu` | `09-infrastructure/modal` | `sa-execute-modal` | `009-infrastructure/sa-execute-modal` |
| `skypilot-multi-cloud-orchestration` | `09-infrastructure/skypilot` | `sa-schedule-skypilot` | `009-infrastructure/sa-schedule-skypilot` |
| `awq-quantization` | `10-optimization/awq` | `sa-quantize-awq` | `010-optimization/sa-quantize-awq` |
| `quantizing-models-bitsandbytes` | `10-optimization/bitsandbytes` | `sa-quantize-bitsandbytes` | `010-optimization/sa-quantize-bitsandbytes` |
| `optimizing-attention-flash` | `10-optimization/flash-attention` | `sa-optimize-attention` | `010-optimization/sa-optimize-attention` |
| `gguf-quantization` | `10-optimization/gguf` | `sa-convert-gguf` | `010-optimization/sa-convert-gguf` |
| `gptq` | `10-optimization/gptq` | `sa-quantize-gptq` | `010-optimization/sa-quantize-gptq` |
| `hqq-quantization` | `10-optimization/hqq` | `sa-quantize-hqq` | `010-optimization/sa-quantize-hqq` |
| `ml-training-recipes` | `10-optimization/ml-training-recipes` | `sa-diagnose-training` | `010-optimization/sa-diagnose-training` |
| `evaluating-code-models` | `11-evaluation/bigcode-evaluation-harness` | `sa-evaluate-code-models` | `011-evaluation/sa-evaluate-code-models` |
| `evaluating-llms-harness` | `11-evaluation/lm-evaluation-harness` | `sa-evaluate-lm-harness` | `011-evaluation/sa-evaluate-lm-harness` |
| `nemo-evaluator-sdk` | `11-evaluation/nemo-evaluator` | `sa-evaluate-nemo` | `011-evaluation/sa-evaluate-nemo` |
| `llama-cpp` | `12-inference-serving/llama-cpp` | `sa-serve-llamacpp` | `012-inference-serving/sa-serve-llamacpp` |
| `sglang` | `12-inference-serving/sglang` | `sa-serve-sglang` | `012-inference-serving/sa-serve-sglang` |
| `tensorrt-llm` | `12-inference-serving/tensorrt-llm` | `sa-serve-tensorrt` | `012-inference-serving/sa-serve-tensorrt` |
| `serving-llms-vllm` | `12-inference-serving/vllm` | `sa-serve-vllm` | `012-inference-serving/sa-serve-vllm` |
| `mlflow` | `13-mlops/mlflow` | `sa-track-mlflow` | `013-mlops/sa-track-mlflow` |
| `experiment-tracking-swanlab` | `13-mlops/swanlab` | `sa-track-swanlab` | `013-mlops/sa-track-swanlab` |
| `tensorboard` | `13-mlops/tensorboard` | `sa-inspect-tensorboard` | `013-mlops/sa-inspect-tensorboard` |
| `weights-and-biases` | `13-mlops/weights-and-biases` | `sa-track-wandb` | `013-mlops/sa-track-wandb` |
| `evolving-ai-agents` | `14-agents/a-evolve` | `sa-evolve-agent-policies` | `014-agents/sa-evolve-agent-policies` |
| `autogpt-agents` | `14-agents/autogpt` | `sa-build-autogpt-workflows` | `014-agents/sa-build-autogpt-workflows` |
| `crewai-multi-agent` | `14-agents/crewai` | `sa-coordinate-crewai` | `014-agents/sa-coordinate-crewai` |
| `langchain` | `14-agents/langchain` | `sa-build-langchain-agents` | `014-agents/sa-build-langchain-agents` |
| `llamaindex` | `14-agents/llamaindex` | `sa-build-llamaindex-research` | `014-agents/sa-build-llamaindex-research` |
| `chroma` | `15-rag/chroma` | `sa-index-chroma` | `015-rag/sa-index-chroma` |
| `faiss` | `15-rag/faiss` | `sa-index-faiss` | `015-rag/sa-index-faiss` |
| `pinecone` | `15-rag/pinecone` | `sa-index-pinecone` | `015-rag/sa-index-pinecone` |
| `qdrant-vector-search` | `15-rag/qdrant` | `sa-index-qdrant` | `015-rag/sa-index-qdrant` |
| `sentence-transformers` | `15-rag/sentence-transformers` | `sa-embed-sentence-transformers` | `015-rag/sa-embed-sentence-transformers` |
| `dspy` | `16-prompt-engineering/dspy` | `sa-optimize-dspy` | `016-prompt-engineering/sa-optimize-dspy` |
| `guidance` | `16-prompt-engineering/guidance` | `sa-constrain-guidance` | `016-prompt-engineering/sa-constrain-guidance` |
| `instructor` | `16-prompt-engineering/instructor` | `sa-extract-instructor` | `016-prompt-engineering/sa-extract-instructor` |
| `outlines` | `16-prompt-engineering/outlines` | `sa-constrain-outlines` | `016-prompt-engineering/sa-constrain-outlines` |
| `langsmith-observability` | `17-observability/langsmith` | `sa-trace-langsmith` | `017-observability/sa-trace-langsmith` |
| `phoenix-observability` | `17-observability/phoenix` | `sa-trace-phoenix` | `017-observability/sa-trace-phoenix` |
| `audiocraft-audio-generation` | `18-multimodal/audiocraft` | `sa-generate-audiocraft` | `018-multimodal/sa-generate-audiocraft` |
| `blip-2-vision-language` | `18-multimodal/blip-2` | `sa-analyze-blip2` | `018-multimodal/sa-analyze-blip2` |
| `clip` | `18-multimodal/clip` | `sa-compare-clip` | `018-multimodal/sa-compare-clip` |
| `evaluating-cosmos-policy` | `18-multimodal/cosmos-policy` | `sa-evaluate-cosmos` | `018-multimodal/sa-evaluate-cosmos` |
| `llava` | `18-multimodal/llava` | `sa-evaluate-llava` | `018-multimodal/sa-evaluate-llava` |
| `fine-tuning-serving-openpi` | `18-multimodal/openpi` | `sa-adapt-openpi` | `018-multimodal/sa-adapt-openpi` |
| `fine-tuning-openvla-oft` | `18-multimodal/openvla-oft` | `sa-adapt-openvla-oft` | `018-multimodal/sa-adapt-openvla-oft` |
| `segment-anything-model` | `18-multimodal/segment-anything` | `sa-segment-sam` | `018-multimodal/sa-segment-sam` |
| `stable-diffusion-image-generation` | `18-multimodal/stable-diffusion` | `sa-generate-diffusion-assets` | `018-multimodal/sa-generate-diffusion-assets` |
| `whisper` | `18-multimodal/whisper` | `sa-transcribe-whisper` | `018-multimodal/sa-transcribe-whisper` |
| `knowledge-distillation` | `19-emerging-techniques/knowledge-distillation` | `sa-distill-models` | `019-emerging-techniques/sa-distill-models` |
| `long-context` | `19-emerging-techniques/long-context` | `sa-extend-context` | `019-emerging-techniques/sa-extend-context` |
| `model-merging` | `19-emerging-techniques/model-merging` | `sa-merge-models` | `019-emerging-techniques/sa-merge-models` |
| `model-pruning` | `19-emerging-techniques/model-pruning` | `sa-prune-models` | `019-emerging-techniques/sa-prune-models` |
| `moe-training` | `19-emerging-techniques/moe-training` | `sa-train-mixture-experts` | `019-emerging-techniques/sa-train-mixture-experts` |
| `speculative-decoding` | `19-emerging-techniques/speculative-decoding` | `sa-evaluate-speculative-decoding` | `019-emerging-techniques/sa-evaluate-speculative-decoding` |
| `academic-plotting` | `20-ml-paper-writing/academic-plotting` | `sa-plot-research-evidence` | `020-ml-paper-writing/sa-plot-research-evidence` |
| `ml-paper-writing` | `20-ml-paper-writing/ml-paper-writing` | `sa-write-evidence-manuscripts` | `020-ml-paper-writing/sa-write-evidence-manuscripts` |
| `presenting-conference-talks` | `20-ml-paper-writing/presenting-conference-talks` | `sa-present-research` | `020-ml-paper-writing/sa-present-research` |
| `systems-paper-writing` | `20-ml-paper-writing/systems-paper-writing` | `sa-write-systems-manuscripts` | `020-ml-paper-writing/sa-write-systems-manuscripts` |
| `brainstorming-research-ideas` | `21-research-ideation/brainstorming-research-ideas` | `sa-form-research-hypotheses` | `021-research-ideation/sa-form-research-hypotheses` |
| `creative-thinking-for-research` | `21-research-ideation/creative-thinking-for-research` | `sa-reframe-research-problems` | `021-research-ideation/sa-reframe-research-problems` |
| `ara-compiler` | `22-agent-native-research-artifact/compiler` | `sa-compile-research-artifacts` | `022-agent-native-research-artifact/sa-compile-research-artifacts` |
| `ara-research-manager` | `22-agent-native-research-artifact/research-manager` | `sa-record-research-provenance` | `022-agent-native-research-artifact/sa-record-research-provenance` |
| `ara-rigor-reviewer` | `22-agent-native-research-artifact/rigor-reviewer` | `sa-review-research-rigor` | `022-agent-native-research-artifact/sa-review-research-rigor` |

Release 2.2.0 adds 34 QEC skills in seven categories, totaling 213. All prior names, aliases, and physical skill paths remain valid.

Release 2.3.0 adds 38 QKD skills in eight categories, totaling 251 skills/45 categories. All prior aliases, names, and physical paths remain valid.

Release 2.4.0 adds 46 hardware skills in ten categories, totaling 297 skills/55 categories. All prior names, paths and aliases remain valid.

Release 2.5.0 adds 40 computational complexity skills in eight categories, totaling 337 skills/63 categories. All prior names, paths and aliases remain valid.

Release 2.6.0 adds 50 ML/AI theory skills in ten categories, totaling 387 skills/73 categories. All prior names, paths and aliases remain valid.

Release 2.7.0 adds 60 research data engineering skills in ten categories, totaling 447 skills/83 categories. All prior names, paths and aliases remain valid.

Release 2.9.0 adds 76 AI for Social Science skills across 12 categories, totaling 523 skills in 95 categories. All 447 previous entry documents, names, paths and aliases remain unchanged.

Release 2.10.0 adds 76 Data Generation, Verification and Analysis workflows in 12 categories, totaling 599 skills in 107 categories. All 523 prior entry documents, names, paths and aliases remain unchanged.

## Release 2.11.0

Added 66 economics skills in 12 categories. All 599 prior names, paths, aliases and SKILL.md bytes are preserved. Existing installed user edits remain protected by installer ownership checks.

## Release 2.12.0

Added 68 Finance workflows across 12 categories. All 665 prior names, paths, aliases and SKILL.md bytes are preserved; existing user-edit protections remain.

## Release 2.13.0

Added 70 Physics workflows across 12 categories. All 733 prior names, paths, aliases and SKILL.md bytes are preserved.

## Release 2.14.0

Added 76 Biology workflows across 13 categories. All 803 prior names, paths, aliases and SKILL.md bytes remain unchanged.

## Release 2.15.0

Added 71 Chemistry workflows across 12 categories. All 879 previous names, paths, aliases and SKILL.md bytes remain unchanged.

## Documentation review — 2.16.0

All 950 skills include an operation scope and source-use record. Select retained definitions for executable operations, context for interpretation and provenance for attribution. See [documented operations](DOCUMENTED_OPERATIONS.md). Names, paths and aliases remain stable.

## ML/GPU research extension — 2.17.0

Added 20 focused workflows across six categories and enriched 13 existing research workflows. Select retained operation definitions, test a known-answer case and preserve independent scientific confirmation. Run `python scripts/validate_ml_gpu_module.py` with the existing validation chain.

