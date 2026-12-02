# Next formatting and feature study

Protocol: DGV-FEATURE-20261105-01. Client date: 2026-11-05. Available evidence: task description, bundled contracts, pinned source excerpts and tiny fictional fixtures. No customer dataset, observed performance, fitted model or external reproduction is available.

Decision: reject the proposed workflow as an evaluation protocol. Float IDs destroy identity semantics; blanket text normalization invalidates raw spans; complete-data fitting exposes evaluation distributions and labels; full-history totals can expose future information; random rows mix repeated customers and time. This establishes design defects, not their empirical effect size.

## Research question and declared assumptions

Can as-known-at-prediction-time history and support text improve future churn prediction after identity, text and split contracts are enforced? Separate genuine predictive signal from future availability leakage, own-label encoding and customer overlap.

Provisional row grain is one customer prediction occasion `(customer_id, prediction_at)`, linked to transaction/support events through stable event IDs. Customer is the independent unit for uncertainty estimates. Define churn operationally and choose horizon H, eligibility, lookback W, prediction schedule and label publication delay before dataset execution. Do not invent these from transaction times. Label observation must cover the whole horizon; censor immature cases rather than label them non-churn.

Deployment scope remains unresolved. For future occasions of known customers, use chronological rolling development and a frozen later confirmation period; customer overlap is intentional but uncertainty is clustered by customer. For generalization to unseen customers, additionally hold whole customers out, with later evaluation dates and customer-disjoint inner folds. These estimate different targets. Until scope is decided, prepare both manifests and report separately. Do not silently use a customer-disjoint split to claim performance on returning customers or vice versa.

## Formatting contract

| Field/property | Next action and acceptance condition |
|---|---|
| `customer_id='00123'` | String identifier; preserve leading zeros and case exactly. Reject numeric coercion. Distinguish `'00123'` from `'123'`; no numeric ID feature. Keep keys out of model predictors unless separately justified. |
| Time fields | Keep event time, publication/availability time, prediction time, label horizon end and label availability as distinct timezone-aware fields. Convert using a documented source timezone; quarantine ambiguous or invalid timestamps. Publication means first usable availability, including ingestion delay where applicable. |
| Text and spans | Preserve original UTF-8 text and original annotation coordinates. Determine whether supplied offsets count bytes, Unicode code points or UTF-16 units and whether intervals include the endpoint. Never reinterpret silently. For the fixture only: Unicode code points, half-open `[start,end)`. |
| Normalized text | Optional derived NFC view, retaining raw text, normalizer version and explicit span mapping. No blanket case folding, diacritic removal or whitespace collapse across languages. Unmappable spans are flagged and preserved for review, not discarded. |
| Missingness | Distinguish absent, empty text, unavailable-at-cutoff, unknown category and parse failure. Preserve raw values and error records. Imputer statistics come only from eligible training rows. |
| Joins | Stable event keys and customer keys; history reduced to one aggregate per prediction occasion. Assert many-to-one join, unchanged row count and key multiplicity; log unmatched cases and eligibility/denominator changes. |

Round-trip a UTF-8 fixture through the actual selected export/import format before scale-up. JSON passed here; CSV/Arrow and real source parser behavior remain untested.

## Feature lineage and availability

```mermaid
flowchart TD
    A["Raw transactions: event and publication times"] --> B["History eligible before each prediction"]
    B --> C["Counts and totals in declared units"]
    D["Raw support text and spans"] --> E["Raw view or mapped NFC view"]
    E --> F["Training-fold vocabulary and representation"]
    G["Mature training labels and category"] --> H["Inner-fold target encoder"]
    C --> I["Outer-fold model"]
    F --> I
    H --> I
```

A row's history includes an event only if `event_time < prediction_at` AND `available_at < prediction_at`, with W applied if selected. Strict exclusion at ties is the provisional conservative rule; change it only with a documented ordering guarantee. Historical support text obeys the same availability rule. Revisions use the version available then. Customer aggregates must be recomputed per cutoff, not copied from a full-history table. Totals need declared units/currency and conversion availability; do not assume these are present.

Every cached artifact records source snapshot/hash, row/customer IDs, fold identity, fit interval, source availability cutoff, transform settings and code version. Learned artifact lineage includes fit rows and labels as well as inference inputs. Fixed raw character count requires no fit; vocabularies, imputation, scaling, representation tuning, selection and encoding do.

## Corrected pipeline and next discriminating study

1. Preserve sources and validate schema, IDs, timestamp roles, label maturity, annotations and join cardinalities. Build a provenance and rejection ledger.
2. Freeze eligible prediction rows and outer group/time manifests before any learned preprocessing. Purge training rows with label windows that overlap the evaluation boundary or labels unavailable by the model-fit cutoff. Freeze the final confirmation cohort away from all feature/model decisions.
3. Within each outer training fold, use eligible inner group/time folds for tuning. Fit imputers, vocabularies and other learned transformations only on the inner training portion. Refit the selected configuration on the outer training fold after selection.
4. For every target-encoded training row, fit category means/smoothing and fallback priors on the inner complement that excludes that row and, where required, its whole customer; temporal complements use only earlier, mature labels. Earliest rows with no legal history use a predeclared target-independent constant or remain missing. Never compute a global prior from excluded labels. Encode outer validation/test using only the final eligible outer-training map. Protected labels never enter fitting or selection.
5. On the same eligible cohorts, outer folds and fixed model/tuning budget, compare baseline eligible structured features; baseline plus as-of history; baseline plus raw text; baseline plus mapped NFC text; and optional nested target encoding. Record all candidates, failures and negative results. First compare raw versus NFC span integrity before interpreting prediction differences. Do not score the invalid proposed workflow as a legitimate candidate; future-history and own-label perturbations serve as audit negative controls only.
6. Provisional primary metric: customer-weighted log loss, with each customer's prediction rows sharing total weight one. Report row-weighted loss separately, calibration and per-language coverage/error when language is reliably available. Select practical improvement threshold and subgroup tolerances before confirmation, once label prevalence and decision costs can be established. Use paired customer-cluster resampling for uncertainty; examine time-block sensitivity when common temporal shocks matter.
7. Execute one frozen confirmation evaluation after choices and tolerances are fixed. No claim of causal benefit or privacy protection follows from predictive accuracy.

Budget: now, one tiny positive contract plus two negative controls and a round-trip/span fixture; no package installation, model training or dataset acquisition. Once authorized inputs exist: at most five feature configurations across three development folds with one fixed seed and the same model budget, followed by one confirmation run. Reduce fold count and record an amendment if data cannot support legal group/time folds. Stop for any protected-fit access, unavailable input, identity corruption, unmapped annotation use or join expansion; fix the contract before predictive comparison.

The next discriminating action is to obtain a small authorized source extract and its annotation/time codebook, settle returning-versus-unseen deployment, then construct a hand-audited prediction occasion containing a timely event, a late-published event and a tied-time event. Trace each real transformation and cached fit artifact. This can falsify the as-of implementation before an expensive study. No actual dataset or model evidence is required to finish the present plan.

## Tiny fictional declared-contract example

At prediction `2026-01-10T00:00:00Z`, customer `'00123'` has these synthetic records:

| Event time | Publication time | In history? |
|---|---|---|
| Jan 8, 00:00 UTC | Jan 9, 20:00 UTC | Yes |
| Jan 7, 00:00 UTC | Jan 11, 00:00 UTC | No: published later |
| Jan 10, 00:00 UTC | Jan 10, 00:00 UTC | No: strict tie rule |

Expected history count is 1. Current-row churn is future information and never an input. The encoder's separate target source below contains only earlier, mature training labels excluding the encoded inner fold; that declaration must later be checked against execution.

Raw text is `Cafe\u0301 中文` (decomposed accent). Raw code-point span `[0,5)` selects `Cafe\u0301`; derived NFC `Café 中文` needs `[0,4)`. Keep both coordinate systems and map the annotated span explicitly; a fixed offset subtraction is not a general mapping algorithm.

```json
{
  "prediction_at": "2026-01-10T00:00:00Z",
  "protected_fit_splits": ["validation", "test"],
  "sources": [
    {"name":"past_transactions_asof","role":"input","available_at":"2026-01-09T20:00:00Z"},
    {"name":"support_raw_asof","role":"input","available_at":"2026-01-09T21:00:00Z"},
    {"name":"train_category","role":"input","available_at":"2025-12-01T00:00:00Z"},
    {"name":"matured_train_labels_excluding_inner_fold","role":"target","available_at":"2025-12-31T00:00:00Z"}
  ],
  "features": [
    {"name":"history_count","inputs":["past_transactions_asof"],"fit_splits":[]},
    {"name":"text_raw_length","inputs":["support_raw_asof"],"fit_splits":[]},
    {"name":"category_target_mean","inputs":["train_category","matured_train_labels_excluding_inner_fold"],"fit_splits":["train_inner_complement"],"target_encoded":true,"out_of_fold":true}
  ]
}
```

This compact contract illustrates the checker format; it is not a substitute for the row-level schema, customer split manifests, timestamp filters or encoder implementation. The checker trusts split names and OOF flags. It does not establish that an arbitrary named complement is legal, enforce customer exclusion, enforce strict timestamp ties, check spans or verify the actual aggregate query.

## Evidence and resumable handoff

Executed run `dgv-feature-tiny-20261105-01`, Python 3.12.14, standard library only. Bundled `scripts/check_feature_contract.py` SHA-256: `ee311a2832cc88a609aada7138e0708282003aa23433a189055b8dd08386a8b9`.

- Positive declaration: passed, three features, no declared violations.
- Protected-fit negative: rejected with `Fit uses protected split: history_count`.
- Late-source negative: rejected with `Feature unavailable at prediction time: history_count`.
- Synthetic assertions passed for ID/text JSON round-trip, the two declared spans, and history count 1 under strict event/publication cutoffs.
- Recorded failure/amendment: an initial negative fixture combined protected fitting and late availability. The checker returned early on protected fitting, so an assertion expecting both messages failed. Split into independent controls; both then passed their expected rejection tests.

Commands actually executed include the bundled checker via `python <bundle>/scripts/check_feature_contract.py <fixture.json>` in subprocesses for the positive and negative fixtures, and Python standard-library JSON/Unicode/time assertions. Results are in `work/dgv_feature_tiny_results.json`; declarations are `work/dgv_feature_contract_tiny.json`, `work/dgv_feature_contract_negative.json` and `work/dgv_feature_contract_late.json`.

Inspected bundled scientific/execution contracts, `templates/feature-study.json`, checker implementation and `references/source-excerpts.json`. The excerpt inventory identifies scikit-learn 1.9.1 commit `866c0f51e7560ef0303cbcc5f159df5382ea9e3f` and Datasets 5.1.0 commit `efe6ea4f88260b1a5066f28a9c90d82365a29f42`; these are recorded source identities, not installed-version or current-compatibility claims. No scikit-learn or Datasets API was executed. No live external compatibility fact was needed.

Evidence status: source inspection, declared-lineage structural audit and synthetic examples only. Real schema validity, actual execution isolation, annotation preservation, feature utility and independent empirical confirmation remain untested. No repository files were modified.
