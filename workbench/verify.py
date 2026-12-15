from __future__ import annotations

import ast
from pathlib import Path

from .models import VerificationResult


def verify_python_tree(root: str | Path) -> list[VerificationResult]:
    base = Path(root)
    results: list[VerificationResult] = []
    files = sorted(base.rglob("*.py"))
    results.append(VerificationResult("python-files-present", bool(files), f"found {len(files)} Python files"))
    for path in files:
        try:
            ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except (SyntaxError, UnicodeDecodeError) as exc:
            results.append(VerificationResult(f"syntax:{path}", False, str(exc)))
        else:
            results.append(VerificationResult(f"syntax:{path}", True, "parsed"))
    return results
