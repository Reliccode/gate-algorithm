from __future__ import annotations

import json
from collections.abc import Mapping
from dataclasses import fields, is_dataclass
from datetime import UTC, datetime
from enum import Enum
from pathlib import Path
from typing import Any


class AuditLedger:
    """Append-only JSONL ledger suitable for diffing, replay, and downstream analysis."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def append(self, event_type: str, payload: Any, *, run_id: str) -> None:
        if not event_type:
            raise ValueError("event_type cannot be empty")
        record = {
            "schema_version": 1,
            "timestamp": datetime.now(UTC).isoformat(),
            "run_id": run_id,
            "event_type": event_type,
            "payload": self._normalize(payload),
        }
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, sort_keys=True, default=str) + "\n")

    def read(self) -> tuple[Mapping[str, Any], ...]:
        if not self.path.exists():
            return ()
        with self.path.open("r", encoding="utf-8") as handle:
            return tuple(json.loads(line) for line in handle if line.strip())

    @classmethod
    def _normalize(cls, payload: Any) -> Any:
        if is_dataclass(payload) and not isinstance(payload, type):
            return {
                field.name: cls._normalize(getattr(payload, field.name))
                for field in fields(payload)
            }
        if isinstance(payload, Enum):
            return payload.value
        if isinstance(payload, Mapping):
            return {str(key): cls._normalize(value) for key, value in payload.items()}
        if isinstance(payload, (tuple, list, set, frozenset)):
            return [cls._normalize(value) for value in payload]
        return payload
