# Documented task scope

Define the research state machine, immutable inputs, decision checkpoints and completion condition. Separate deterministic orchestration from Activities that perform I/O or computation. Assign stable operation identities to external effects and persist results by identity. Reconcile an existing effect before retrying an Activity whose acknowledgement was lost. Use documented Activity retry and timeout behavior for transient failures; bound scientific attempts and expenditure separately from Workflow lifetime. Test Activities with fixtures and Workflows with the documented test environment. Inject worker restart, delayed completion, duplicate delivery and cancellation around each external effect. Replay saved histories against candidate changes before rollout. Resume the recorded scientific plan, preserving completed observations and labeling amended hypotheses explicitly.

Read complete retained units by source identity in `source-excerpts.json` before choosing API arguments. Match the installed package and component to the recorded pin; choose an explicitly defined operation and verify one small case before scale-up. Keep separately pinned components distinct.

## Available definitions

- `temporal:2`: temporalio/activity.py (definition).
- `temporal:6`: temporalio/worker/_replayer.py (definition).
- `temporal:10`: docs/develop/python/workflows/timeouts.mdx (definition).
- `temporal:11`: docs/develop/python/workflows/cancellation.mdx (definition).
- `temporal:12`: docs/develop/python/best-practices/testing-suite.mdx (definition).
- `temporal:15`: hello/hello_activity_retry.py (definition).
- `temporal:19`: replay/README.md (context).
- `temporal:28`: hello/hello_cancellation.py (definition).

Report checks actually executed and preserve the evidence for failures, null effects and alternative explanations.

## Replay interface selection

Use the signature in the retained SDK implementation (`temporal:6`) and verify the installed signature before running a replay. Keep documentation, SDK and example component pins separate. Reconcile ambiguous external effects before resubmission; an eventually consistent lookup miss does not establish that no job exists.
