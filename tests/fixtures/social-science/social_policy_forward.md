# Prospective analysis plan: digital benefit portals and trust

**Status:** design proposal based on the scenario and bundled source excerpts. No respondent data, policy dates, estimates, software execution, or empirical validation are available. The known facts are five staggered district introductions, two later suspensions, repeated survey respondents, a trust outcome, post-rollout satisfaction, and proposed LLM interview coding. No effect direction or size follows from these facts.

The next action is to build a district-by-period policy-history and comparison-support table before selecting an estimator. The proposed regression combines treatment timing, treatment reversals, a potentially treatment-induced control, dependent observations, and an unvalidated measurement instrument. Changing the regression syntax alone would not resolve these problems.

## 1. Establish the question and recover essential inputs

Provisional primary question: among the population eligible for the district benefit program, what is the effect of introducing portal access on survey-measured trust during periods when the portal remains available, compared with no introduction? Actual eligibility, survey coverage, trust referent, and survey timing must be established before this becomes a frozen estimand. Distinguish trust in the benefit agency from general institutional trust and satisfaction with portal service.

Request a minimal data dictionary and authorized, deidentified files containing:

- Exact announcement, launch, suspension, and any restart dates; survey interview dates; rollout eligibility, intensity and alternative service channels; reasons for adoption and suspension; contemporaneous benefit reforms and district shocks.
- Stable respondent, household if relevant, district and wave identifiers; district moves; original trust items, wording, scales, recall periods and missing codes; baseline covariates; survey sampling weights, strata and clusters; recruitment and follow-up dispositions.
- Interview sampling and recruitment records, original-language transcripts, interviewer guides, consent and permitted uses, and any existing human annotations.

Record five districts as the policy assignment units; person-wave is the survey observation unit, and people are repeated. District is the principal policy inference unit. More respondents do not create more independent policy assignments. The number of waves, respondents, outside comparison districts, and pre-policy periods remains unknown. Do not assume that never-treated districts exist: all five eventually adopt.

## 2. Audit policy histories and choose an identifiable target

For each district-period, record active availability, first adoption cohort, exposure duration, announcement status, suspension/restart status, respondent counts and eligible comparison districts. Separate never-exposed, not-yet-exposed, currently active and previously exposed states. A suspended district is not an untreated control: its residents may retain effects of earlier exposure.

Declare an anticipation window from announcement and implementation evidence, provisionally zero only if those records support it. Controls at a given comparison date must remain unexposed and outside that anticipation window. Exclude already-treated districts from the primary comparison pool. Once the last eligible comparison district adopts, untreated comparisons disappear; later effects cannot be recovered by adding fixed effects. Publish unsupported cohort-times explicitly.

The reversals require an explicit decision:

1. **Restricted launch effect while active:** use only supported cohort-time contrasts before a district's suspension and before a comparison district's exposure/anticipation. Report that this targets supported active periods, not the effect of uninterrupted rollout in all five districts. Explain that restricting to longer uninterrupted spells can select districts based on policy outcomes; truncation does not identify counterfactual continued access after suspension.
2. **Effect of initial introduction with subsequent implementation as observed:** an absorbing “ever introduced” indicator can represent assignment to this policy history, if that is the substantive question. Effects after suspension then include the consequences of suspension and prior exposure; they are not effects of current portal availability. Its interpretation and assumptions must be declared before analysis.
3. **Current access or suspension effect:** requires a method explicitly allowing treatment switching and history-dependent/carryover effects, plus credible comparisons among districts with suitable prior histories. The supplied excerpts do not establish such an operation. First assess support, suspension causes and carryover; if credible contrasts are absent, report descriptive trajectories and obtain more districts or periods rather than force a causal estimate.

Freeze the primary target after this audit and before examining effect estimates. Preserve this initial proposal and record any amendment and its reason.

## 3. Identification and primary estimation

For a supported adoption design, estimate cohort-time average treatment effects using never-treated controls only if additional verified districts supply them; otherwise use eligible not-yet-treated controls. The bundled `did-0005` excerpt documents `att_gt` inputs including outcome, time, person ID, first-treatment cohort, covariates, control group and anticipation. It is a candidate for a compatible absorbing-adoption design, not evidence that reversals are handled. Merely censoring post-suspension rows does not establish compatibility: verify unbalanced-panel handling and avoid a default that silently drops entire people or changes the target population. If the chosen restricted comparisons cannot be represented correctly, do not run that estimator.

Assumptions to defend include conditional parallel trends in untreated trust, adequate baseline overlap, no anticipation outside the declared window, stable outcome measurement, and no material cross-district interference. Investigate portal access across borders, information spillovers and respondent migration. Document concurrent policies and adoption/suspension decisions that may respond to declining trust or service failures. These mechanisms can defeat identification despite an attractive event-study graph.

Do not interpret an ordinary two-way fixed-effect treatment coefficient as the primary causal effect. With staggered timing and heterogeneous dynamic effects, it can combine inappropriate already-treated comparisons. Retain a conventional specification, if useful, only as a labeled descriptive benchmark. The bundled `fixest::feols` and `sunab` signatures do not themselves solve switching or identify suitable comparison groups.

Exclude post-rollout satisfaction from the adjustment set for the total effect. It may mediate portal effects or induce collider bias. Use only prespecified pre-exposure confounders supported by the substantive model and available before relevant exposure; distinguish truly baseline satisfaction from the proposed post-policy measurement. Study satisfaction separately as a secondary outcome or exploratory mechanism. A direct or mediated effect requires another estimand and additional identification assumptions.

## 4. Measurement, selection and competing explanations

Freeze trust item IDs, scoring, reverse coding, scale direction, minimum answered items and survey reference periods. Use documented original scoring; if unavailable, develop and pilot a candidate instrument before confirmation. Assess whether item meaning and response patterns differ by wave, language and district. Do not treat reliability alone as construct validation.

Tabulate follow-up, refusals, structural skips and item nonresponse by district and policy history. Compare baseline trust and characteristics of retained and lost respondents. Declare whether the target is the original eligible cohort or each wave's eligible population. Preserve design weights; assess justified nonresponse weighting and sensitivity to nonrandom attrition rather than silently reporting complete cases.

Competing explanations and discriminating observations are:

| Explanation | Next informative observation |
|---|---|
| Faster, easier benefit access increases trust | Independently recorded processing times or access barriers, aligned with trust timing |
| Exclusion, errors or outages reduce trust | Service failures and interview accounts including residents with low digital access |
| A broader reform or shock changes trust | Policy chronology and a prespecified outcome plausibly unaffected by the portal but exposed to that shock |
| Changing participation or question interpretation creates the pattern | Attrition/composition audit and stable-item, language and mode comparisons |
| Suspension follows deteriorating service or trust | Pre-suspension operational and trust histories, with timing of suspension decisions |

These are prospective tests, not observed mechanisms. Mechanism correlations alone will not establish mediation.

## 5. Aggregation, uncertainty and robustness

Report each supported cohort-time contrast and its underlying district and respondent counts. Define event time relative to launch; retain suspension annotations. Choose an event horizon supported by actual clean comparisons. Aggregate using declared, nonnegative target-population/cohort weights, preserving survey design where appropriate. Show both weights and cohort composition by horizon; use a common supported cohort set for a balanced dynamic summary when feasible. Do not extrapolate unsupported tails or let changing cohort composition masquerade as dynamics.

Five policy clusters severely limit inference. Cluster uncertainty at district, account for repeated people and survey structure as appropriate, and disclose the small number of assignments. Routine cluster-robust or bootstrap intervals and simultaneous bands are not automatically reliable here. Inspect district-specific estimates and leave-one-district-out results when comparisons remain supported. Randomization inference is defensible only with an actual, justified assignment mechanism; a wild cluster procedure is not a cure for five nonrandom districts. If reliable uncertainty cannot be justified, report the limitation and prioritize additional independent districts rather than nominal significance.

Inspect pre-policy estimates and their uncertainty, but do not condition inclusion on a pretrend p-value; lack of rejection does not establish parallel trends. Prespecify alternative anticipation windows, baseline covariate sets, attrition assumptions, weight choices and suspension restrictions. Select one primary outcome and aggregate contrast; label additional outcomes, horizons and subgroups secondary and state a multiplicity rule before estimation.

If suitable event-study estimates and credible covariance can be produced, use the bundled HonestDiD operations for sensitivity to departures from parallel trends. Explicitly map coefficient order, omitted reference period, pre/post counts, covariance rows/columns and the target-weight vector. Declare the violation scale/grid and report how conclusions change, including a breakdown value where meaningful. An interval defaulting to the first post-period does not answer a multi-period target. These procedures do not repair unsupported comparisons, reversal misspecification or unreliable five-cluster covariance.

## 6. Protect evaluation and validate interview coding

A causal survey analysis does not require a random row train/test split. If prediction or learned nuisance components are used, define their deployment target separately. Keep every observation of a respondent, and linked household or source document where relevant, in one partition. For future prediction, train on earlier information and evaluate later periods with an appropriate person-level separation; for district generalization, hold out districts while acknowledging only five exist. Fit preprocessing and tune models only within training material. Freeze a final evaluation set before tuning. Report prediction performance separately from causal identification.

LLM sentiment labels are measurements generated by an instrument, not independent validation of the portal effect or survey trust. Interviews can examine mechanisms and divergent experiences, but sentiment and trust are different constructs and interview selection can be policy-dependent. Define a context-sensitive coding rubric that separates portal satisfaction, institutional trust, mixed statements and uncertainty. Include negative cases, rare categories, languages and digitally excluded residents.

Use independent trained human coders on a protected participant-level sample, blinded to model labels and, where feasible, policy/effect results. Record disagreement and adjudication rather than presuming human labels infallible. Freeze the rubric, prompt, model revision, preprocessing and decoding; evaluate class-specific errors and subgroup/language performance on held-out material. Record source provenance and consent; use only authorized channels. Audit whether coding error varies by exposure status. If labels enter quantitative analyses, propagate material annotation uncertainty or show plausible misclassification sensitivity. Preserve qualitative context and contradictory excerpts.

## Completion and next decision

The present deliverable is this prospective protocol. No estimates, sensitivity results, validated labels, installed-package claims or executed checks are claimed. Source identities are the bundled `did` 2.5.1 (`did-0005`, `did-0006`), `fixest` 0.14.2 (`fixest-0006`, `fixest-0010`) and HonestDiD 0.2.8 excerpts (`HonestDiD-0005`, `HonestDiD-0006`), with provenance hashes in `references/source-excerpts.json`. These are recorded source revisions, not verified runtime versions or complete method documentation.

Maintain a study record with population and estimand, input provenance, policy histories, construct map, partition IDs, exclusions, weights, assumptions, all attempted specifications and negative cases, version/signature checks, commands actually run, outputs and dated amendments. Once data access exists, inspect full callable definitions and installed signatures and run a small representative check before full analysis. Use a finite debugging budget and preserve failures; do not install or claim execution from the excerpts alone.

**Next discriminating action:** complete the five-district adoption/suspension and survey-wave table, including announcement dates and suspension reasons. It determines which launch contrasts have uncontaminated controls, whether any suspension comparison is credible, and whether a causal study is feasible with the available histories. If no supported contrast exists, the concrete next study is to obtain additional credible comparison districts or earlier waves and validate trust measurement; otherwise proceed to freeze the supported estimand and analysis choices above.
