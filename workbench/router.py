from __future__ import annotations

import json
import os

from .models import Route, Task


def available_models() -> dict[str, list[str]]:
    raw = os.getenv("WORKBENCH_MODELS", "")
    if not raw:
        return {}
    try:
        value = json.loads(raw)
    except json.JSONDecodeError:
        return {}
    return value if isinstance(value, dict) else {}


def route(task: Task, role: str = "worker") -> Route:
    models = available_models()
    provider = next(iter(models), "unconfigured")
    selected = models.get(provider, [])
    model = selected[0] if selected else None
    return Route(role, provider, model, "selected from runtime configuration; no model identifier is hardcoded", bool(model))
