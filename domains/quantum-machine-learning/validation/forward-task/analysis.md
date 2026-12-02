# Assessment of the supplied exploratory ZNE study

Decision: retain the unmitigated estimator for this setting. Investigate the ZNE variability before considering further use. These four repeats give no support for adopting the tested ZNE protocol on mean-squared error (MSE), even though its average happens to equal the ideal expectation.

This is a reanalysis of supplied exploratory simulation summaries. No new experiments, simulator measurements, or hardware calls were run. The circuit, observable, noise model, execution logs, raw counts, and per-scale estimates were not supplied.

| Paired repeat | Unmitigated | ZNE | Unmitigated squared error | ZNE squared error | ZNE minus raw squared error |
|---|---:|---:|---:|---:|---:|
| 1 | 0.55 | 0.22 | 0.0025 | 0.0784 | 0.0759 |
| 2 | 0.52 | 0.78 | 0.0004 | 0.0784 | 0.0780 |
| 3 | 0.51 | 0.31 | 0.0001 | 0.0361 | 0.0360 |
| 4 | 0.54 | 0.69 | 0.0016 | 0.0361 | 0.0345 |

The reference expectation is 0.5. Each complete estimate used 4,096 shots, so the comparison is matched on total shots: 8,192 per pair and 32,768 across the supplied study. ZNE's 4,096 shots cover both factors [1, 3]; they are not 4,096 shots at each factor. The allocation between factors is unknown. Matching shots does not establish matching circuit depth, gate count, or runtime.

| Descriptive statistic across four independent repeats | Unmitigated | ZNE |
|---|---:|---:|
| Mean estimate | 0.53000 | 0.50000 |
| Estimated signed bias (mean minus truth) | 0.03000 | 0.00000 |
| Sample variance (divisor n−1) | 0.00033333 | 0.07633333 |
| Sample standard deviation | 0.01825742 | 0.27628488 |
| Standard error of mean, assuming independent repeats | 0.00912871 | 0.13814244 |
| Empirical MSE, mean squared error of individual estimates | 0.00115000 | 0.05725000 |
| Root empirical MSE | 0.03391165 | 0.23926972 |

ZNE has 49.78 times the empirical MSE and 229 times the sample variance. It has greater squared error in every supplied pair. The mean paired increase in squared error is 0.05610, with sample standard deviation 0.02409855 and standard error 0.01204927. These are descriptive uncertainty estimates from only four independent units. They do not establish population performance or support a broad claim about ZNE.

The empirical decomposition uses divisor n, not n−1:

`empirical MSE = (mean − truth)^2 + mean((estimate − mean)^2)`.

For the raw estimator this is `0.00115 = 0.0009 + 0.00025`; for ZNE it is `0.05725 = 0 + 0.05725`. The zero estimated bias is cancellation between large positive and negative errors. It does not prove that ZNE is unbiased. The primary unit here is a complete 4,096-shot estimate; averaging all four repeats would be a different, 16,384-shot estimator per method. Its realized cancellation must not replace this repeat-level comparison.

With two factors and a fixed linear extrapolation, the intercept is

`ZNE = (3/2) y(1) − (1/2) y(3)`.

Its variance is `2.25 Var[y(1)] + 0.25 Var[y(3)] − 1.5 Cov[y(1), y(3)]`. Negative extrapolation weights can amplify noise. Under independent scales, equal allocation, and equal per-shot variance, its shot-noise variance would be five times a raw estimator using all 4,096 shots. Those assumptions were not established here; the observed variance ratio of 229 cannot be attributed to shot splitting alone. Under the same illustrative assumptions, a 3:1 allocation minimizes variance and still gives a fourfold variance factor. These calculations diagnose a possible mechanism; they do not describe measured scale-level behavior.

Two factor means determine a line exactly. There are no residual degrees of freedom to test linear fit adequacy. The supplied aggregates cannot verify ideal equivalence of folded circuits, compilation preservation, the actual noise scaling, covariance, or sensitivity to factors. Folding may not scale a readout-dominated error source. No estimates were clipped, and the fixed-before-runs linear choice is accepted as supplied. These results should not be used to select a new fit against the same final target truth.

The next research action is to recover existing per-scale counts, shot allocation, randomization/seeds, circuit definitions, and compilation/noise records. Check the extrapolation arithmetic and expected variance before allocating a fresh simulator study. If those records are unavailable, record that blocker and treat a future study as a newly specified experiment rather than a replication. The accompanying outline is prospective; none of it has been executed.
