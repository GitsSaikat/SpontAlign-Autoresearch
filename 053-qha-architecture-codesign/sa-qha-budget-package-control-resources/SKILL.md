---
name: sa-qha-budget-package-control-resources
description: "Use when you need to connect device architecture to physical packaging, wiring, thermal and control constraints."
---

# Budget package and control resources

## Inputs and scope

Architecture/layout, interconnect/control/readout model, temperature stages and resource assumptions. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inventory lines/ports, multiplexing, bandwidth, power/thermal budgets, packaging area and signal return paths.
2. Separate measured hardware capacities from extrapolated assumptions and include classical control/readout overhead.
3. Check consistency between circuit connectivity, package fields and instrument/cryogenic constraints.
4. Compare alternatives with matched operation requirements and quantify bottleneck/sensitivity mechanisms.
5. Identify missing measurements needed for a scalable claim and avoid presenting a resource spreadsheet as demonstrated integration.

## Checks and failure handling

- Multiplexing can move cost into crosstalk, bandwidth, calibration or latency.
- Thermal/material figures without operating-condition provenance do not establish feasibility.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Resource ledger, physical interface checks, bottleneck tradeoffs and validation requirements. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
