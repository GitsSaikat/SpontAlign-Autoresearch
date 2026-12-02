# Scientific decision card: empirical finance

For excess asset returns r_it = alpha_i + beta_i' f_t + epsilon_it define factor formation, risk-free series, currency, sampling and date alignment. Time-series loadings, cross-sectional premiums and traded/nontraded-factor restrictions answer different questions. Generated regressors and estimated beta uncertainty require appropriate inference.

Overlapping h-period returns and common market shocks create dependence. Record HAC bandwidth, clustering, bootstrap block, small-sample convention and independent-unit counts. Preserve all tested factors, outcomes, windows and parameters. Selection-aware uncertainty cannot repair leakage or invalid causal assumptions.

For a simple GARCH(1,1), h_t=omega+alpha*epsilon_(t-1)^2+beta*h_(t-1), specify the actual innovation and admissibility assumptions. Inspect persistence, boundary estimates, residual tails and out-of-origin performance. Annualized mean/volatility or Sharpe transformations require explicit sampling assumptions; serial dependence and smoothing can invalidate naive comparisons. Market microstructure studies must test cleaning, synchronization and sampling effects before claiming a new mechanism.

For loss L and confidence alpha, VaR_alpha is the declared alpha-quantile; ES_alpha=(1/(1-alpha))*integral_alpha^1 VaR_u du under the chosen convention. Keep loss versus return signs and discrete mass treatment explicit. Tail metrics estimated from few exceptions have substantial uncertainty. Evaluate VaR exception frequency and dependence, and supported ES/joint-tail scores as appropriate; a historical fit or no observed exception is not evidence of zero tail risk.
