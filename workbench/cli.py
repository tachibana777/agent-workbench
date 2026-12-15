from __future__ import annotations

import argparse
import json
from dataclasses import asdict

from .orchestrator import prepare


def main() -> int:
    parser = argparse.ArgumentParser(prog="workbench")
    parser.add_argument("objective")
    args = parser.parse_args()
    result = prepare(args.objective)
    print(json.dumps({key: asdict(value) for key, value in result.items()}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
