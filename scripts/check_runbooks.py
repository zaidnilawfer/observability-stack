#!/usr/bin/env python3
"""Fail if any alerting rule lacks a runbook_url, or links to a missing runbook.

Every alert should tell the on-call engineer what to do. This check runs in
CI so an alert can't be merged without one.

Usage: python3 scripts/check_runbooks.py [rules_dir] [runbooks_dir]
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

RUNBOOK_PREFIX = "https://github.com/zaidnilawfer/observability-stack/blob/main/runbooks/"


def check(rules_dir: Path, runbooks_dir: Path) -> list[str]:
    problems: list[str] = []
    for rules_file in sorted(rules_dir.glob("*.rules.yml")):
        doc = yaml.safe_load(rules_file.read_text()) or {}
        for group in doc.get("groups", []):
            for rule in group.get("rules", []):
                alert = rule.get("alert")
                if not alert:
                    continue  # recording rule
                where = f"{rules_file.name}: {alert}"
                url = (rule.get("annotations") or {}).get("runbook_url")
                if not url:
                    problems.append(f"{where}: missing runbook_url")
                    continue
                if not url.startswith(RUNBOOK_PREFIX):
                    problems.append(f"{where}: runbook_url must start with {RUNBOOK_PREFIX}")
                    continue
                runbook = runbooks_dir / url.removeprefix(RUNBOOK_PREFIX)
                if not runbook.is_file():
                    problems.append(f"{where}: runbook not found at {runbook}")
    return problems


def main() -> int:
    rules_dir = Path(sys.argv[1] if len(sys.argv) > 1 else "prometheus/rules")
    runbooks_dir = Path(sys.argv[2] if len(sys.argv) > 2 else "runbooks")
    problems = check(rules_dir, runbooks_dir)
    for p in problems:
        print(f"::error::{p}")
    if problems:
        print(f"{len(problems)} alert(s) without a valid runbook", file=sys.stderr)
        return 1
    print("Every alert links to an existing runbook.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
