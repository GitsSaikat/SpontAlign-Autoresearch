# Structural model verification

Specify states s, choices a, feasibility A(s), transitions and preferences. A generic Bellman equation is V(s)=max_{a in A(s)} {u(s,a)+beta E[V(s')|s,a]}. Verify feasibility and residuals across the state space, including constrained and off-grid cases. Distinguish residual size from a proved approximation-error bound.

For distributions check nonnegative mass summing to one, transitions, tails and stationary/terminal behavior. Record calibration moments separately from untargeted validation moments. For equilibrium solve F(x;theta,closure)=0 and report scaled residuals for all relevant budgets and markets. Check sensitivity to grids, integration, horizons and starts. Retain equilibrium multiplicity and nonconvergence.

For policy comparisons record shock units, financing, government closure, cohort incidence and welfare convention. Sequence-space responses are local approximations whose accuracy depends on shock magnitude. A long-run steady state does not show transition welfare. Retrieve detailed Dynare implementation documentation before executing commands; its supplied landing page does not provide that evidence.
