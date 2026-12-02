# Forecasts under known information

At origin o estimate f_o using I(o), then forecast y_(o+h). Fit imputation, scaling, feature selection and tuning using only information inside that origin. Unknown future exogenous paths require their own forecasts or an explicit conditional-scenario label. A calendar date on a row does not prove the series was published then.

Compare with naive/seasonal benchmarks on the same origin-horizon-target records. Report horizon-specific MAE/RMSE or an appropriate asymmetric loss; avoid percentage errors near zero. For quantile or interval forecasts assess proper scores and coverage with uncertainty. Overlapping h-step errors are dependent; a comparison that treats all errors as independent overstates precision.

For VAR/VECM keep transformations, integration/rank decisions and identifying shock restrictions attached. Orthogonalized shocks inherit ordering assumptions. For volatility models retain return scale, innovation distribution, persistence and tail/backtest diagnostics. Structural breaks chosen after observing errors are exploratory partitions.
