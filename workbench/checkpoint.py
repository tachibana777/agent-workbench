from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path


def write_checkpoint(root: str | Path, phase: str, summary: str, next_action: str) -> Path:
    target = Path(root) / ".workbench" / "checkpoint.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps({"timestamp": datetime.now(timezone.utc).isoformat(), "phase": phase, "summary": summary, "next_action": next_action}, indent=2) + "\n", encoding="utf-8")
    return target
