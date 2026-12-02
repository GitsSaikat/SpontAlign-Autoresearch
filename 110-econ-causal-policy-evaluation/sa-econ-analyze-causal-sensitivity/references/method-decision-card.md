# Policy effects and identifying variation

For staggered adoption define ATT(g,t) = E[Y_t(1)-Y_t(0) | G=g]. Record comparison groups, anticipation, treatment permanence and the weights used to aggregate. An event-time average can change cohort composition across horizons. Use simultaneous uncertainty when making claims over a path and inspect overlap.

For RD, the sharp local estimand is the difference in outcome limits at the cutoff; fuzzy RD divides by the treatment-probability discontinuity under additional assumptions. Record score resolution, effective local sample, bandwidth and bias-correction convention. Density and balance diagnostics cannot prove continuity or eliminate concurrent eligibility changes.

For heterogeneous effects, distinguish sample-split discovery from honest evaluation. Conditional ignorability is an assumption even with flexible nuisance models. For synthetic DiD check panel structure and donor contamination before estimation. Match uncertainty to assignment; resampling rows in a clustered design is generally wrong. Define sensitivity ranges before choosing a conclusion and retain breakdown or partially identified results.
