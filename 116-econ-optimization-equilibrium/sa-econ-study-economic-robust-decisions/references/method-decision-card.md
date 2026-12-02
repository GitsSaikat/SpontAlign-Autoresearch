# Optimization and equilibrium certificates

For max_x W(x) subject to g(x)<=0 and h(x)=0, define units, normative objective, implementable decisions and real constraints. Check a tiny feasible instance and reconstruct the objective independently. Preserve solver name/version, model class, starts, scaling, tolerances, primal residuals and status. An exit code and the existence of a solution file do not imply optimality.

LP duals may support local shadow-price interpretations under the stated problem. For integer or nonconvex models disclose integrality gaps, bounds or local-solution status; avoid treating every multiplier as a global marginal welfare value. Complementarity conditions need primal, dual and complementarity residual checks. Calibration, closure and numeraire determine equilibrium meaning.

For uncertain decisions compare expected welfare, minimax regret and explicit protection constraints as different criteria. Evaluate chosen policies on independent scenarios and retain infeasible outcomes. Scenario probabilities require evidence or an explicit assumed-prior label. Report whose outcomes drive the objective and how protection constraints alter allocation.
