# Selected bibliography

This is a starting map, not a complete literature review. GATE should be compared against the strongest relevant formulation for each workload rather than against one generic baseline.

## Adaptive resource allocation and early stopping

- Li, Jamieson, DeSalvo, Rostamizadeh, and Talwalkar. **Hyperband: A Novel Bandit-Based Approach to Hyperparameter Optimization.** arXiv:1603.06560.
- Falkner, Klein, and Hutter. **BOHB: Robust and Efficient Hyperparameter Optimization at Scale.** arXiv:1807.01774.
- Li et al. **A System for Massively Parallel Hyperparameter Tuning.** arXiv:1810.05934. Introduces ASHA in a distributed tuning system.

## Multi-fidelity optimization

- Do and Zhang. **Multi-fidelity Bayesian Optimization: A Review.** arXiv:2311.13050.

## Software systems and reference platforms

- Ax: adaptive experimentation platform.
- BoTorch: Bayesian optimization research library on PyTorch.
- Nevergrad: gradient-free optimization platform.
- Optuna: hyperparameter optimization framework with pruning and distributed workflows.

## Comparison dimensions

For each related method, document: candidate state, resource model, constraint semantics, evaluator dependency model, uncertainty model, failure handling, distributed behavior, theoretical guarantees, auditability, and benchmark assumptions.
