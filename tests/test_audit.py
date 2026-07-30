from gate.audit import AuditLedger


def test_ledger_is_append_only_jsonl(tmp_path) -> None:
    ledger = AuditLedger(tmp_path / "events.jsonl")
    ledger.append("route", {"candidate": "x"}, run_id="run-1")
    ledger.append("outcome", {"value": 1.2}, run_id="run-1")
    records = ledger.read()
    assert [record["event_type"] for record in records] == ["route", "outcome"]
    assert all(record["schema_version"] == 1 for record in records)


def test_ledger_normalizes_nested_dataclasses(tmp_path) -> None:
    from gate.models import CandidateState

    ledger = AuditLedger(tmp_path / "events.jsonl")
    state = CandidateState("x", "e", 0.5, 0.2, 0.4, 1.0, 0.9)
    ledger.append("state", {"items": (state,)}, run_id="run-2")
    payload = ledger.read()[0]["payload"]
    assert payload["items"][0]["candidate_id"] == "x"
