# Allocation policy

GATE does not prescribe one universal acquisition function. It defines the information required for a policy to make an auditable route.

The reference score combines:

- predicted objective or feasibility gain;
- current uncertainty;
- probability that a candidate belongs to the elite set;
- evaluator reliability;
- estimated execution cost.

A simplified score is:

\[
S(x,v) = \frac{\left(w_g g(x,v) + w_u U(x) + w_e P_{elite}(x)\right)
\cdot \rho(v)}{c_v^{\alpha}}
\]

This is a transparent baseline, not a claim of optimality. Learned policies, Bayesian acquisition functions, queue-aware schedulers, or domain rules may implement the same interface.

## Elite protection

A cost-efficient controller can still be wrong if it eliminates rare high-value candidates too early. GATE therefore treats elite retention as an explicit risk and reports `EliteMiss@k`.
