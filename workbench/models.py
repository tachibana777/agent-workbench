from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(frozen=True)
class Task:
    objective: str
    domain: str
    complexity: str
    capabilities: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class Plan:
    objective: str
    phases: list[str]
    acceptance_criteria: list[str]
    risks: list[str]


@dataclass(frozen=True)
class Route:
    role: str
    provider: str
    model: str | None
    reason: str
    verified: bool


@dataclass(frozen=True)
class VerificationResult:
    name: str
    passed: bool
    details: str


def to_jsonable(value: Any) -> Any:
    return asdict(value) if hasattr(value, "__dataclass_fields__") else value
