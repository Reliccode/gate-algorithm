# System architecture

The reference implementation is intentionally modular:

- **domain models** contain serializable contracts;
- **constraint kernel** owns feasibility classification;
- **evaluator DAG** owns dependency validation and admissibility;
- **allocation policy** scores candidate-evaluator actions;
- **controller** coordinates routing without embedding evaluator-specific logic;
- **audit ledger** records append-only events;
- **benchmark layer** remains outside production modules.

This separation allows policies and evaluators to evolve independently while retaining stable experiment and audit contracts.
