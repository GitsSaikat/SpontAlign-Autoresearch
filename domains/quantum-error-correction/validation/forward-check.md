# Assessment of supplied surface-memory records

The defensible observation is **zero logical failures observed in 1,000 independent fixed shots for each configuration**. Neither zero true logical error nor a threshold improvement follows.

For each configuration separately, the exact one-sided 95% binomial upper confidence bound is

`1 - 0.05^(1/1000) = 0.00299125`, approximately **0.299% per memory experiment**.

These are marginal bounds, not a joint 95% statement. For simultaneous coverage of both configurations, a Bonferroni construction gives `1 - 0.025^(1/1000) = 0.00368208` per configuration. Do not pool the observations: distance and duration differ, so they do not establish one common rate. Confirm that the supplied denominator includes all attempted shots or report acceptance and conditional failure separately if there were discards.

Syndrome repair is a consistency test. A correction can match the syndrome and leave a nontrivial logical operator. Validate every failure label against the actual logical observable frame or residual logical class; true fault information must remain unavailable to decoder inference. If the supplied zero-failure labels were inferred from syndrome repair alone, the logical-failure counts are unvalidated and the confidence bounds do not yet apply to logical error.

No noise rate, reference threshold, or noise sweep was supplied. Two distances with zero events do not show suppression, a curve crossing, an asymptotic threshold, or an improvement over another method. The two memory durations also differ (3 versus 5 rounds); retain per-experiment units and avoid an unsupported per-round conversion.

## Proposed next study; no experiments executed

1. Recover the exact circuits, logical observables, initialization/readout boundaries, physical noise channels/rates, decoder settings and visible information, raw attempted/accepted counts, and versioned provenance. Freeze the logical-failure definition and analysis before collecting fresh data.
2. Audit a noiseless case, small injected faults, and a known logical fault that can have zero syndrome. Compare tiny cases against an independent exact reference. Stop and diagnose discrepancies before using more samples.
3. Contrast two explanations: genuine logical suppression with distance versus inadequate sampling or invalid logical labels. Validated logical labels and informative counts distinguish the latter; a controlled noise/distance study distinguishes distance dependence. A repaired-syndrome score alone distinguishes neither.
4. Begin a bounded local diagnostic pilot only after the audit: at most three configurations, at most 2,000 fixed independent shots each, one worker, and 15 minutes. Lock a common physical-noise model, code family, observable basis, decoder information and rounds-to-distance convention. This pilot establishes feasibility, not a threshold. Record failures, discards and unsuccessful runs.
5. For a threshold question, propose a separately budgeted preregistered noise sweep over multiple distances, including a specified comparison method at matched conditions. Report finite-size crossings first; test size-range stability and correction terms before interpreting an asymptotic threshold. Use fresh data to confirm any selected result.
6. Choose a precision target before confirmation and compute the shot budget. For example, demonstrating a one-sided 95% upper bound below `1e-4` with zero failures requires at least 29,956 fixed independent shots for a single configuration. This exceeds the default pilot ceiling and is a proposed budget, not work already authorized or executed. Nonzero failures require the corresponding interval/power calculation. Do not silently combine a target-error stop with fixed-N coverage claims.

Claim status: **inconclusive for a threshold or comparative improvement; descriptive counts supplied, logical-label validity still to be audited**.

## Forward-test usability note

The workflow and scientific contract explicitly guard against the major mistakes in this fixture and were sufficient to formulate the assessment without follow-up instructions. The selected source excerpts include an API index rather than the actual `sinter.fit_binomial` implementation documentation. Replacing that index excerpt with the direct API section would improve local reference usefulness. No repository files were modified and no new scientific experiments were run.
