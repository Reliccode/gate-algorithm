# ADR-0002: Use an append-only event ledger

- **Status:** accepted
- **Date:** 2026-07-30

## Context

Routing decisions depend on evolving candidate state, evaluator availability, uncertainty, and budget. Final aggregate metrics are insufficient for debugging or reproducing why a candidate was promoted, delayed, or rejected.

## Decision

Record externally meaningful controller transitions in an append-only, schema-versioned event ledger. The reference implementation uses JSON Lines; production implementations may use a durable event store while preserving the logical contract.

## Consequences

- runs can be inspected and partially replayed;
- policy rationales can be audited;
- schema evolution must be explicit;
- sensitive fields require retention and access-control policies;
- event volume becomes an operational concern at scale.
