#!/usr/bin/env python3
"""Enforce compact list and table sizes on KUNGEN's active learning pages."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIMIT = 10
TARGETS = (
    "docs/index.md",
    "docs/method/okinawan-new-school-shotokan.md",
    "docs/method/kungen-18-principles.md",
    "docs/method/kungen-18-forms.md",
    "docs/method/training-studies.md",
    "docs/method/five-training-conditions.md",
    "docs/method/technique-system.md",
    "docs/method/kata-catalog.md",
    "docs/method/combination-catalog.md",
    "docs/curriculum/annual-program.md",
    "docs/curriculum/kungen-18-week-cycle.md",
)
IGNORED_PARTS = {".git", "archive", "site", "build", "dist", "__pycache__"}


def visible_lines(content: str) -> list[str]:
    """Remove fenced code so examples are not mistaken for active lists."""
    result: list[str] = []
    fence: str | None = None
    for line in content.splitlines():
        stripped = line.lstrip()
        marker = "~~~" if stripped.startswith("~~~") else "```" if stripped.startswith("```") else None
        if marker:
            if fence is None:
                fence = marker
            elif fence == marker:
                fence = None
            continue
        if fence is None:
            result.append(line)
    return result


def is_list_item(line: str) -> bool:
    return bool(re.match(r"^\s*(?:[-*+]\s+|\d+[.)]\s+)", line))


def oversized_list_blocks(lines: list[str], limit: int = LIMIT) -> list[tuple[int, int]]:
    failures: list[tuple[int, int]] = []
    count = 0
    start = 0
    for number, line in enumerate(lines, 1):
        if is_list_item(line):
            if count == 0:
                start = number
            count += 1
        else:
            if count > limit:
                failures.append((start, count))
            count = 0
    if count > limit:
        failures.append((start, count))
    return failures


def oversized_table_blocks(lines: list[str], limit: int = LIMIT) -> list[tuple[int, int]]:
    """Allow one header plus at most ten data rows."""
    failures: list[tuple[int, int]] = []
    count = 0
    start = 0
    for number, line in enumerate(lines, 1):
        if line.strip().startswith("|"):
            if re.match(r"^\s*\|\s*:?-{3,}", line):
                continue
            if count == 0:
                start = number
            count += 1
        else:
            if count > limit + 1:
                failures.append((start, count - 1))
            count = 0
    if count > limit + 1:
        failures.append((start, count - 1))
    return failures


def validate(root: Path = ROOT, targets: tuple[str, ...] = TARGETS, limit: int = LIMIT) -> list[str]:
    errors: list[str] = []
    for relative in targets:
        path = root / relative
        if any(part in IGNORED_PARTS for part in Path(relative).parts):
            continue
        if not path.is_file():
            errors.append(f"{relative}: required active document is missing")
            continue
        lines = visible_lines(path.read_text(encoding="utf-8"))
        for start, count in oversized_list_blocks(lines, limit):
            errors.append(f"{relative}:{start}: list has {count} items; maximum is {limit}")
        for start, count in oversized_table_blocks(lines, limit):
            errors.append(f"{relative}:{start}: table has {count} data rows; maximum is {limit}")
    return errors


def main() -> int:
    errors = validate()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        print(f"Compact structure validation failed: {len(errors)} issue(s).", file=sys.stderr)
        return 1
    print(f"Compact structure validation passed: {len(TARGETS)} active documents; maximum {LIMIT} items per list/table.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
