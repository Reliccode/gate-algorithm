# Assumptions

The initial formulation assumes:

1. evaluator cost is positive and can be estimated before execution;
2. dependencies form a DAG;
3. constraint margins use a documented sign convention;
4. evaluator reliability can be estimated or at least declared;
5. high-fidelity truth exists for retrospective benchmark evaluation;
6. policy decisions can be logged without exposing prohibited data.

Each assumption should be stress-tested. Future work should cover stochastic cost, cyclic refinement workflows, missing truth labels, correlated failures, and non-stationary reliability.
