from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any

from .storage import append_jsonl


def run_retrain(payload: dict[str, Any], log_path: Path) -> dict[str, Any]:
    record = {
        "id": payload.get("id"),
        "triggered_by": payload.get("triggered_by"),
        "note": payload.get("note"),
        "status": "completed",
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }
    append_jsonl(log_path, record)
    return record
