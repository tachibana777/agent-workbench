from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AdapterManifest:
    name: str
    platform: str
    status: str
    evidence: str


def load_manifests(root: str | Path) -> list[AdapterManifest]:
    manifests = []
    for path in sorted((Path(root) / "adapters").glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        manifests.append(AdapterManifest(data["name"], data["platform"], data["status"], data["evidence"]))
    return manifests
