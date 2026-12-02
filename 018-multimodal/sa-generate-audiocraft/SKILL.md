---
name: sa-generate-audiocraft
description: "Use when you need to generate research audio using a compatible AudioCraft model."
---

# Generate and evaluate audio with AudioCraft

## Inputs and scope

Model/checkpoint rights, prompts or conditioning audio, sample rate, duration, seeds, and evaluation purpose. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Confirm runtime/checkpoint compatibility and usage restrictions before downloading or generating.
2. Specify conditioning, duration, sampling, channels, and random generator settings.
3. Generate a small batch and inspect waveform shape, sample rate, clipping, silence, and prompt correspondence.
4. Save lossless audio with generation metadata and evaluate perceptual/task quality using an appropriate blinded protocol if comparison is requested.

## Checks and failure handling

- Distinguish waveform samples from seconds and preserve sample-rate metadata through resampling.
- Label generated audio as synthetic and report model validated scope; reproducible seeds do not guarantee cross-device bit identity.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Audio files, generation manifest, signal checks, and any scoped quality assessment. Record the checks executed and their evidence.

## Resources

- [references/advanced-usage.md](references/advanced-usage.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
