# SpontAlign-Autoresearch — computational complexity

40 scientific workflows in 8 categories. Start with `sa-cc-lead-discovery`. Select documented procedures, establish scientific assumptions, execute a tiny reference case, and continue toward the recorded research question.

# SpontAlign-Autoresearch task routing

Choose the smallest documented scientific task and resolve its public skill name through the catalog.

## Questions, conjectures, and research design

| Skill | Scientific procedure |
|---|---|
| `sa-cc-lead-discovery` | investigate a computational complexity question through a bounded conjecture, challenge, and confirmation cycle |
| `sa-cc-form-falsifiable-conjectures` | turn an informal performance or hardness question into precise competing statements |
| `sa-cc-audit-theorem-literature` | establish the exact relationship between a proposed complexity result and prior work |
| `sa-cc-lock-research-protocol` | make proof search and complexity experiments reproducible without repeated researcher instructions |
| `sa-cc-prioritize-proof-obligations` | choose the next lemma, counterexample search, or experiment that most reduces scientific uncertainty |

## Representations, computation models, and costs

| Skill | Scientific procedure |
|---|---|
| `sa-cc-specify-computation-model` | make the machine semantics and resource measure explicit before deriving a complexity claim |
| `sa-cc-audit-encoding-size` | detect hidden instance expansion and pseudo-polynomial complexity claims |
| `sa-cc-define-resource-semantics` | connect program execution to the exact time, space, or weighted resource being analyzed |
| `sa-cc-formalize-asymptotic-statements` | express and manipulate complexity bounds with correct domains, limits, and side conditions |
| `sa-cc-transfer-model-bounds` | justify complexity preservation when changing representations, machines, or program abstractions |

## Algorithmic upper bounds and amortized analysis

| Skill | Scientific procedure |
|---|---|
| `sa-cc-derive-loop-bounds` | derive a justified runtime bound from loop structure, invariants, and value growth |
| `sa-cc-solve-cost-recurrences` | derive asymptotic bounds from a recurrence justified by algorithm semantics |
| `sa-cc-design-amortized-potentials` | explain and prove aggregate operation costs through a potential or accounting invariant |
| `sa-cc-analyze-space-bit-costs` | derive space or bit-complexity bounds that expose costs hidden by operation counting |
| `sa-cc-refine-verified-algorithms` | preserve functional correctness and resource bounds while refining an abstract algorithm |

## Reductions, completeness, and lower bounds

| Skill | Scientific procedure |
|---|---|
| `sa-cc-construct-efficient-reductions` | prove an efficient reduction with correct direction, encoding, and resource overhead |
| `sa-cc-prove-membership-completeness` | separate and establish the obligations needed for a complexity-class completeness result |
| `sa-cc-derive-lower-bound-families` | construct and validate lower-bound arguments for a precisely stated computation model |
| `sa-cc-audit-conditional-hardness` | derive conditional consequences without presenting conjectures as proved separations |
| `sa-cc-compose-reduction-chains` | prevent semantic and quantitative errors when chaining known complexity results |

## Parameterized, randomized, and specialized complexity

| Skill | Scientific procedure |
|---|---|
| `sa-cc-analyze-parameterized-complexity` | study which structural parameters explain tractability and which claims require parameterized reductions |
| `sa-cc-analyze-randomized-costs` | derive probabilistic guarantees with explicit randomness, stopping, and adversarial assumptions |
| `sa-cc-analyze-approximation-costs` | connect accuracy guarantees with encoded input size and computational cost |
| `sa-cc-analyze-parallel-oracle-costs` | expose work, depth, communication, and oracle costs hidden by a sequential operation count |
| `sa-cc-map-specialized-complexity` | scope quantum, query, circuit, communication, or average-case complexity research without inventing source coverage |

## Formalization, proof checking, and trusted assumptions

| Skill | Scientific procedure |
|---|---|
| `sa-cc-select-proof-environment` | choose a proof ecosystem based on required theorems, semantics, and reproducible dependencies |
| `sa-cc-prove-lean-cost-bounds` | formalize a justified algorithm-cost theorem in Lean using explicit cost functions and mathlib asymptotics |
| `sa-cc-prove-coq-complexity-theorems` | reuse the complexity library definitions to establish computability, reductions, or class results |
| `sa-cc-prove-isabelle-resource-bounds` | formalize algorithm costs or amortized guarantees with supported Isabelle frameworks |
| `sa-cc-audit-proof-trust` | check whether a machine-checked result supports the scientific claim being made |

## Program abstraction and automated resource analysis

| Skill | Scientific procedure |
|---|---|
| `sa-cc-abstract-integer-programs` | construct a sound integer transition model for automated cost analysis |
| `sa-cc-run-koat-analysis` | obtain and interpret automated runtime bounds for a supported integer transition system |
| `sa-cc-run-aprove-analysis` | use a verified AProVE configuration to investigate termination or program complexity |
| `sa-cc-diagnose-analysis-failures` | turn unknown results or loose bounds into informative semantic or mathematical questions |
| `sa-cc-crosscheck-analysis-results` | investigate agreement or disagreement between automatic analyses and independent arguments |

## Counterexamples, empirical evidence, and discovery

| Skill | Scientific procedure |
|---|---|
| `sa-cc-search-counterexample-families` | falsify candidate bounds or identify missing hypotheses using adversarial structured instances |
| `sa-cc-design-scaling-experiments` | measure computational scaling without confusing finite runtime observations with asymptotic proofs |
| `sa-cc-reproduce-complexity-results` | reconstruct a theorem or analyzer result before extending it |
| `sa-cc-confirm-complexity-findings` | test a promising complexity claim through independent evidence and explicit claim gates |
| `sa-cc-synthesize-next-discovery` | turn positive, negative, or inconclusive results into an honest research contribution and next study |

## Scientific execution

Read [CC scientific contract](CC_SCIENTIFIC_CONTRACT.md). Use the bundled source definitions and operations, keep evidence linked to the actual run, and preserve study inputs and proof hypotheses.
