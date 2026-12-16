#!/usr/bin/env python3
"""Validate Kungen's governance register against its JSON schema and Markdown metadata."""

from __future__ import annotations

import json
import sys
from pathlib import Path, PurePosixPath
from typing import Any

import yaml
from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
REGISTER_PATH = ROOT / "data/governance/readiness.json"
SCHEMA_PATH = ROOT / "data/schemas/readiness.schema.json"


def read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read valid JSON from {path.relative_to(ROOT)}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"{path.relative_to(ROOT)} must contain a JSON object")
    return value


def read_frontmatter(path: Path) -> dict[str, Any]:
    try:
        content = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ValueError(f"Cannot read {path.relative_to(ROOT)}: {exc}") from exc

    if not content.startswith("---\n"):
        raise ValueError(f"{path.relative_to(ROOT)} is missing YAML frontmatter")

    try:
        _, frontmatter, _body = content.split("---", 2)
        metadata = yaml.safe_load(frontmatter)
    except (ValueError, yaml.YAMLError) as exc:
        raise ValueError(f"Invalid YAML frontmatter in {path.relative_to(ROOT)}: {exc}") from exc

    if not isinstance(metadata, dict):
        raise ValueError(f"Frontmatter in {path.relative_to(ROOT)} must be a mapping")
    return metadata



def repository_file(relative_path: str) -> Path | None:
    """Resolve a registered document without allowing absolute or escaping paths."""
    if (
        not relative_path
        or "\\" in relative_path
        or "\0" in relative_path
        or PurePosixPath(relative_path).is_absolute()
        or any(part in ("", ".", "..") for part in relative_path.split("/"))
    ):
        return None

    root = ROOT.resolve()
    try:
        candidate = (root / relative_path).resolve()
        candidate.relative_to(root)
    except (OSError, RuntimeError, ValueError):
        return None
    return candidate if candidate.is_file() else None


def main() -> int:
    try:
        schema = read_json(SCHEMA_PATH)
        register = read_json(REGISTER_PATH)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(register), key=lambda error: list(error.path))
    if errors:
        for error in errors:
            location = ".".join(str(part) for part in error.path) or "<root>"
            print(f"ERROR: {location}: {error.message}", file=sys.stderr)
        return 1

    seen_ids: set[str] = set()
    seen_paths: set[str] = set()
    for item in register["documents"]:
        doc_id = item["id"]
        relative_path = item["path"]

        if doc_id in seen_ids:
            print(f"ERROR: duplicate document id: {doc_id}", file=sys.stderr)
            return 1
        if relative_path in seen_paths:
            print(f"ERROR: duplicate document path: {relative_path}", file=sys.stderr)
            return 1
        seen_ids.add(doc_id)
        seen_paths.add(relative_path)

        path = repository_file(relative_path)
        if path is None:
            print(
                f"ERROR: registered document is missing or escapes the repository: {relative_path}",
                file=sys.stderr,
            )
            return 1

        try:
            metadata = read_frontmatter(path)
        except ValueError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 1

        for field in ("id", "status"):
            if metadata.get(field) != item[field]:
                print(
                    f"ERROR: {relative_path}: frontmatter {field!r} "
                    f"does not match readiness register",
                    file=sys.stderr,
                )
                return 1

        if not metadata.get("title") or not metadata.get("version"):
            print(f"ERROR: {relative_path}: title and version are required", file=sys.stderr)
            return 1

    print(
        f"OK: schema valid; {len(register['documents'])} registered documents "
        f"exist and their IDs/statuses match frontmatter."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
