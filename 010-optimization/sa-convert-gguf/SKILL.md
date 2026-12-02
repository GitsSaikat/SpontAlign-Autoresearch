---
name: sa-convert-gguf
description: "Use when you need to convert a supported model to GGUF and assess quantization variants."
---

# Convert and quantize GGUF models

## Inputs and scope

Source checkpoint/tokenizer, converter/runtime revisions, target device, and quality/size constraints. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Confirm converter support for the architecture and preserve tokenizer, special-token, and chat-template metadata.
2. Convert to a higher-precision GGUF baseline before selecting lower-bit variants.
3. If using an importance matrix, build it from calibration-only inputs and retain its provenance.
4. Load each variant in the actual target runtime and compare the same prompts, contexts, and decoding settings.

## Checks and failure handling

- Check tokenization and baseline logits or outputs before attributing differences to quantization.
- Record RAM/VRAM, offloaded layers, file size, and throughput separately.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Conversion commands, model/quantization hashes, tokenizer parity check, and deployment tradeoff report. Record the checks executed and their evidence.

## Resources

- [references/advanced-usage.md](references/advanced-usage.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
