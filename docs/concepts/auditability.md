# Auditability

Every externally meaningful state transition should be reconstructable from an event ledger.

Minimum event types:

- candidate admitted;
- constraint observed;
- constraint verdict emitted;
- evaluator became admissible;
- route selected;
- route skipped and reason;
- evaluation started, completed, failed, or timed out;
- budget updated;
- candidate promoted or eliminated;
- run stopped and stopping reason.

Records should include schema version, run ID, timestamp, candidate ID, evaluator ID, source version, configuration digest, and the policy rationale available at decision time.
