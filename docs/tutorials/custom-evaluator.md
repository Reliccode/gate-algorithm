# Adding an evaluator

1. define a stable evaluator identifier;
2. declare cost, reliability, and prerequisites in an `EvaluatorNode`;
3. implement execution outside the DAG metadata object;
4. return an `EvaluationOutcome` with observed cost and latency;
5. append start, completion, and failure events to the audit ledger;
6. add deterministic unit tests and a seeded integration example;
7. document failure semantics, retry policy, and approximation class.
