---
name: sa-transcribe-whisper
description: "Use when you need to transcribe or evaluate speech recognition using Whisper."
---

# Transcribe audio with Whisper

## Inputs and scope

Audio and permission to process it, language/task, runtime/model, timestamp requirements, and evaluation references. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect audio duration, sample rate, channels, clipping, and silent regions before decoding.
2. Choose transcription versus translation explicitly and record language detection, chunking, and decoding settings.
3. Transcribe with source timestamps, preserving uncertain words and speaker labels only when supported by separate evidence.
4. Review a representative sample including silence, accents, noise, and chunk boundaries; score against references where available.

## Checks and failure handling

- Check hallucinated text on silence and language mismatches.
- Do not infer speakers, exact timing, or verbatim accuracy merely from fluent output; distinguish translation from original-language transcription.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Timestamped transcript, audio/decoding manifest, uncertainty annotations, and sampled accuracy report. Record the checks executed and their evidence.

## Resources

- [references/languages.md](references/languages.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
