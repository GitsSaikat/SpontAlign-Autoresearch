# Scientific decision card: strategies and execution

Write an event ledger: information available -> decision -> order -> venue arrival -> fill/reject -> fees/financing -> holdings/cash/equity. Check event order rather than just chronological input rows. A signal calculated from a bar close cannot automatically trade at that already observed close.

Reconcile equity_t = cash_t + sum_j position_j,t * price_j,t under the stated marking convention. Changes should match trading, external flows, dividends, costs and revaluation. Test tiny round trips, shorts, insufficient cash, rejected orders and liquidation. Shared engine defaults can explain apparent strategy differences.

Freeze search family, universe, costs and holdout before tuning. Keep every trial and account for overlap, exposure, multiplicity and dependence. Stress queue position, feed/order latency, liquidity, impact and borrow availability. Replay does not establish fills or market impact under a real order stream. Report gross and net results and capacity conditional on assumptions; do not claim simulated profit improves public welfare.
