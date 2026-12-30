#!/usr/bin/env python3
"""Validate the KUNGEN storm overlay against canonical karate content owners."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = Path("data/storm-doctrine.v1.json")
SCHEMA_PATH = Path("data/schemas/storm-doctrine.v1.schema.json")

EXPECTED_LAYER_IDS = ["L00", "L10", "L20", "L30", "L40", "L50", "L60", "L70"]
EXPECTED_PRINCIPLES = ["ground", "wind", "thunder", "lightning", "stillness"]
EXPECTED_ROLES = {
    "Участник A",
    "Участник B",
    "Партнёр A",
    "Партнёр B",
    "Инструктор",
    "Наблюдатель",
    "Судья",
    "Демонстратор",
}


def read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read valid JSON from {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return value


def validate_payload(
    payload: dict[str, Any],
    schema: dict[str, Any],
    root: Path = ROOT,
) -> list[str]:
    """Return deterministic, actionable errors without mutating the payload."""
    errors: list[str] = []
    validator = Draft202012Validator(schema, format_checker=FormatChecker())

    schema_errors = sorted(
        validator.iter_errors(payload),
        key=lambda error: (list(error.path), error.message),
    )
    for error in schema_errors:
        location = ".".join(str(part) for part in error.path) or "<root>"
        errors.append(f"{DATA_PATH}:{location}: {error.message}")

    if schema_errors:
        return errors

    principles = payload["principles"]
    principle_ids = [item["id"] for item in principles]
    if principle_ids != EXPECTED_PRINCIPLES:
        errors.append(
            "principle order must be ground, wind, thunder, lightning, stillness"
        )

    layers = payload["layers"]
    layer_ids = [item["id"] for item in layers]
    if layer_ids != EXPECTED_LAYER_IDS:
        errors.append("layers must appear once in canonical L00..L70 order")

    for section_name, entries in (("principles", principles), ("layers", layers)):
        for index, entry in enumerate(entries):
            for relative in entry["canonical_refs"]:
                candidate = Path(relative)
                if candidate.is_absolute() or ".." in candidate.parts:
                    errors.append(
                        f"{section_name}[{index}] contains non-canonical path: {relative}"
                    )
                    continue
                if not (root / candidate).is_file():
                    errors.append(
                        f"{section_name}[{index}] references missing source: {relative}"
                    )

    program = payload["program"]
    expected_start = 1
    for block in program:
        start, end = block["weeks"]
        if start != expected_start:
            errors.append(
                f"{block['id']} starts at week {start}; expected week {expected_start}"
            )
        if end < start:
            errors.append(f"{block['id']} has a reversed week range")
        expected_start = end + 1
        if block["annual_program_ref"] != "docs/curriculum/annual-program.md":
            errors.append(f"{block['id']} must project the canonical annual programme")
    if expected_start != 53:
        errors.append(f"program ends at week {expected_start - 1}; expected week 52")

    for mode in payload["practice_modes"]:
        if mode["id"] == "S":
            forbidden = set(mode.get("forbids", []))
            required_forbidden = {
                "free_sparring",
                "throws",
                "falls",
                "chokes",
                "joint_locks",
            }
            if not required_forbidden.issubset(forbidden):
                errors.append("S mode must forbid unsupervised high-risk partner work")
        if mode["id"] == "P_PLUS" and mode.get("not_home_practice") is not True:
            errors.append("P_PLUS must remain explicitly outside home practice")

    roles = payload["anonymization"]["allowed_roles"]
    if set(roles) != EXPECTED_ROLES:
        errors.append("allowed_roles must match the repository anonymization standard")
    if payload["anonymization"]["personification"] is not False:
        errors.append("personification must remain disabled")
    if payload["anonymization"]["named_training_characters"] is not False:
        errors.append("named training characters must remain disabled")
    if payload["anonymization"]["free_text_identity_mapping"] is not False:
        errors.append("identity mapping must remain disabled")

    ownership = payload["ownership"]
    capabilities = [item["capability"] for item in ownership]
    if len(capabilities) != len(set(capabilities)):
        errors.append("each capability must have exactly one ownership record")

    return errors


def validate_repository(root: Path = ROOT) -> list[str]:
    payload = read_json(root / DATA_PATH)
    schema = read_json(root / SCHEMA_PATH)
    return validate_payload(payload, schema, root)


def main() -> int:
    try:
        errors = validate_repository()
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    payload = read_json(ROOT / DATA_PATH)
    print(
        "OK: "
        f"{len(payload['principles'])} principles, "
        f"{len(payload['layers'])} layers, "
        f"{len(payload['program'])} blocks / 52 weeks, "
        f"{len(payload['practice_modes'])} practice modes; "
        "canonical references, anonymization and ownership are consistent."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
