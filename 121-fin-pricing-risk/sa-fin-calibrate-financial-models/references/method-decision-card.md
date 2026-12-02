# Scientific decision card: pricing

For deterministic cash flows PV=sum_k CF_k*DF(t_k), subject to explicit settlement and accrued-interest conventions. Inspect the entire schedule before the price. State valuation date, quote scale, notional, curve, collateral, day count and compounding. Reprice calibration instruments and compare simple present values independently.

For a vanilla European option under compatible assumptions, put-call parity is C-P=discounted_forward_value-discounted_strike; use the actual dividends/carry/settlement convention. Apply only identities justified by the contract. Test zero maturity, zero exposure, notional scaling and applicable price bounds.

For sensitivities define factor and bump in native units and whether dependent curves/models recalibrate. Compare analytic/AD results with centered finite differences over sensible bump sizes, keeping nondifferentiable cases visible. For Monte Carlo report standard error separately from discretization and model error. For exposure/XVA define legal netting, collateral/margin, closeout, default dependence and simulation measure before aggregating adjustments.
