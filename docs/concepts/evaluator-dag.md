# Evaluator DAG

The evaluator DAG represents the fact that expensive evaluation is rarely a flat list.

For evaluator node \(v\), GATE records:

- estimated cost \(c_v\);
- reliability \(r_v\);
- dependency set \(\operatorname{pred}(v)\);
- domain metadata such as fidelity, hardware, timeout, or failure policy.

An evaluator is admissible for a candidate only when its dependencies have completed and candidate-level constraints allow execution.

## Why a DAG

A DAG makes the execution contract inspectable, validates impossible dependency cycles before a run, and provides a natural boundary for caching, retry, parallelism, and provenance.

## Example

```mermaid
flowchart LR
    K[Constraint kernel] --> P[Proxy model]
    P --> M[Medium-fidelity simulation]
    M --> H[High-fidelity simulation]
    M --> C[Compliance check]
    H --> F[Final verification]
    C --> F
```
