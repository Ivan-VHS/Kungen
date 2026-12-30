#!/usr/bin/env python3
"""Enforce KUNGEN's karate-only style, curriculum and machine-data contract."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
PROFILE = "data/karate/style-profile.v1.json"
PROFILE_SCHEMA = "data/schemas/karate-style-profile.schema.json"
TAXONOMY = "data/technique-taxonomy.json"
TECHNIQUES = "data/technique-catalog.json"
RENKEI = "data/renkei-index.json"
COMBINATIONS = "docs/method/combination-catalog.md"
MKDOCS = "mkdocs.yml"
ARCHIVE = "docs/research/comparative-martial-arts-150.md"

ACTIVE_CORE_DOCS = (
    "README.md",
    "README.ru.md",
    "README.uk.md",
    "README.zh-CN.md",
    "docs/index.md",
    "docs/method/kungen-karate-style-standard.md",
    "docs/method/okinawan-new-school-shotokan.md",
    "docs/method/technique-library.md",
    "docs/method/technique-system.md",
    "docs/method/combination-catalog.md",
    "docs/method/core-methodology.md",
    "docs/method/architecture.md",
    "docs/method/karate-movement-and-maai.md",
    "docs/method/maai-and-initiative.md",
    "docs/method/close-range-principles.md",
    "docs/method/soft-power-contour.md",
    "docs/method/bamboo-principle.md",
    "docs/method/torikomu.md",
    "docs/method/kungen-18-principles.md",
    "docs/method/five-boundary-conditions.md",
    "docs/method/resolve-control.md",
    "docs/method/low-transition-renkei-24-48.md",
    "docs/method/movement-functions.md",
    "docs/school/identity.md",
    "docs/school/history.md",
    "docs/school/plague-flyte-standard.md",
    "docs/school/five-functional-pillars.md",
    "docs/curriculum/karate-core-syllabus.md",
    "docs/curriculum/learning-map.md",
    "docs/curriculum/annual-program.md",
    "docs/practice/home-practice.md",
    "docs/practice/practical-complex.md",
)

LEGACY_MODULES = (
    re.compile(r"\bMotaseta\b", re.IGNORECASE),
    re.compile(r"\bSelective Combat Synthesis\b", re.IGNORECASE),
    re.compile(r"адаптивн\w*\s+тайдзюцу", re.IGNORECASE),
    re.compile(r"\bUKM\b"),
)
FOREIGN_STYLES = (
    re.compile(r"\bboxing\b", re.IGNORECASE),
    re.compile(r"\bmuay[ -]?thai\b", re.IGNORECASE),
    re.compile(r"\bjudo\b", re.IGNORECASE),
    re.compile(r"\bjujutsu\b", re.IGNORECASE),
    re.compile(r"\baikido\b", re.IGNORECASE),
    re.compile(r"\btaekwondo\b", re.IGNORECASE),
    re.compile(r"\bkung[ -]?fu\b", re.IGNORECASE),
    re.compile(r"\bMMA\b"),
    re.compile(r"\bwrestling\b", re.IGNORECASE),
    re.compile(r"\bsambo\b", re.IGNORECASE),
    re.compile(r"\bBJJ\b"),
    re.compile(r"\bsanda\b", re.IGNORECASE),
    re.compile(r"\bwing[ -]?chun\b", re.IGNORECASE),
    re.compile(r"\bkickboxing\b", re.IGNORECASE),
    re.compile(r"\bpanantukan\b", re.IGNORECASE),
    re.compile(r"\bGoju(?:-ryu)?\b", re.IGNORECASE),
    re.compile(r"\bShorin(?:-ryu)?\b", re.IGNORECASE),
)
FORBIDDEN_DATA_TERMS = (
    re.compile(r"\bMotaseta\b", re.IGNORECASE),
    re.compile(r"\bukemi\b", re.IGNORECASE),
    re.compile(r"\bkuzushi\b", re.IGNORECASE),
    re.compile(r"\bnage-waza\b", re.IGNORECASE),
    re.compile(r"\bde-ashi-barai\b", re.IGNORECASE),
    re.compile(r"X-MOTASETA", re.IGNORECASE),
)
EXPECTED_DOMAINS = {
    "KUN-ST", "KUN-TS", "KUN-UC", "KUN-UK", "KUN-GR",
    "KUN-MV", "KUN-DT", "KUN-PT", "KUN-SR",
}
EXPECTED_CURRICULUM = [
    "kihon", "kata", "bunkai", "renkei", "maai", "taisabaki", "kumite", "shinsa"
]
RETAINED_TECHNIQUE_IDS = {"KUN-MO-001", "KUN-MO-002", "KUN-MO-003"}


def read_json(relative: str) -> dict[str, Any]:
    try:
        value = json.loads((ROOT / relative).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"{relative}: cannot read valid JSON: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"{relative}: expected a JSON object")
    return value


def validate_scope_text(relative_path: str, content: str) -> list[str]:
    """Return policy violations for an active document; archives are not scanned."""
    if relative_path.startswith(("docs/research/", "docs/archive/")):
        return []
    violations: list[str] = []
    for pattern in LEGACY_MODULES:
        for match in pattern.finditer(content):
            violations.append(
                f"{relative_path}: retired module reference {match.group(0)!r}"
            )
    if relative_path in ACTIVE_CORE_DOCS:
        for pattern in FOREIGN_STYLES:
            for match in pattern.finditer(content):
                violations.append(
                    f"{relative_path}: external martial art in active core {match.group(0)!r}"
                )
    return violations


def main() -> int:
    errors: list[str] = []
    try:
        profile = read_json(PROFILE)
        schema = read_json(PROFILE_SCHEMA)
        profile_errors = sorted(
            Draft202012Validator(schema).iter_errors(profile),
            key=lambda error: list(error.path),
        )
        for error in profile_errors:
            location = ".".join(str(part) for part in error.path) or "<root>"
            errors.append(f"{PROFILE}:{location}: {error.message}")

        taxonomy = read_json(TAXONOMY)
        techniques = read_json(TECHNIQUES)
        renkei = read_json(RENKEI)

        domain_ids = {item["id"] for item in taxonomy.get("domains", [])}
        if domain_ids != EXPECTED_DOMAINS:
            errors.append(
                f"{TAXONOMY}: domain IDs mismatch; expected={sorted(EXPECTED_DOMAINS)}, "
                f"actual={sorted(domain_ids)}"
            )

        layers = {item["id"] for item in taxonomy.get("curriculum_layers", [])}
        if "karate_close_range" not in layers or "motaseta" in layers:
            errors.append(f"{TAXONOMY}: active curriculum layers contain a legacy branch")

        if set(profile.get("active_scope", {}).get("taxonomy_domains", [])) != EXPECTED_DOMAINS:
            errors.append(f"{PROFILE}: taxonomy_domains must match the active technique taxonomy")

        curriculum = profile.get("active_scope", {}).get("curriculum")
        if curriculum != EXPECTED_CURRICULUM:
            errors.append(f"{PROFILE}: active curriculum order/content is not canonical")

        technique_items = techniques.get("items", [])
        technique_by_id = {item.get("id"): item for item in technique_items}
        if len(technique_by_id) != len(technique_items):
            errors.append(f"{TECHNIQUES}: duplicate technique IDs")
        for technique_id in RETAINED_TECHNIQUE_IDS:
            item = technique_by_id.get(technique_id)
            if item is None:
                errors.append(f"{TECHNIQUES}: compatibility ID missing: {technique_id}")
            elif item.get("category") not in {"movement", "distance", "movement-transition", "recovery-control"}:
                errors.append(
                    f"{TECHNIQUES}: {technique_id} must resolve to a karate movement/distance study"
                )
        if any(item.get("category") in {"grappling-principle", "falling", "throw-category"} for item in technique_items):
            errors.append(f"{TECHNIQUES}: non-karate grappling/fall/throw category is active")

        entries = renkei.get("entries", [])
        entry_ids = [item.get("id") for item in entries]
        expected_ids = {
            f"{family}-{number:02d}"
            for family in ("F", "X")
            for number in range(1, 51)
        }
        if len(entry_ids) != 100 or set(entry_ids) != expected_ids:
            errors.append(f"{RENKEI}: expected exactly 100 stable Renkei IDs (F-01..50, X-01..50)")
        if any(item.get("group_id") == "X-MOTASETA" for item in entries):
            errors.append(f"{RENKEI}: retired X-MOTASETA group remains active")
        for item in entries:
            item_text = " ".join(
                str(item.get(key, ""))
                for key in ("title", "source_group", "source_note", "primary_domain", "group_id")
            )
            for pattern in FORBIDDEN_DATA_TERMS:
                if pattern.search(item_text):
                    errors.append(f"{RENKEI}:{item.get('id')}: legacy technique marker {pattern.pattern}")

        combination_source = (ROOT / COMBINATIONS).read_text(encoding="utf-8")
        for item in entries:
            heading = f"### {item['id']} · "
            if heading not in combination_source:
                errors.append(f"{COMBINATIONS}: source heading missing: {item['id']}")

        for relative in ACTIVE_CORE_DOCS:
            path = ROOT / relative
            if not path.is_file():
                errors.append(f"required active karate document missing: {relative}")
                continue
            content = path.read_text(encoding="utf-8")
            errors.extend(validate_scope_text(relative, content))

        for relative in (TECHNIQUES, RENKEI):
            content = (ROOT / relative).read_text(encoding="utf-8")
            for pattern in FORBIDDEN_DATA_TERMS:
                if pattern.search(content):
                    errors.append(f"{relative}: legacy data marker {pattern.pattern}")

        navigation = (ROOT / MKDOCS).read_text(encoding="utf-8")
        for retired in ("adaptive-taijutsu.md", "selective-combat-synthesis.md", "motaseta.md"):
            if retired in navigation:
                errors.append(f"{MKDOCS}: retired module is still in active navigation: {retired}")
        if "karate-core-syllabus.md" not in navigation:
            errors.append(f"{MKDOCS}: the karate core syllabus is not in navigation")
        if "kungen-karate-style-standard.md" not in navigation:
            errors.append(f"{MKDOCS}: the official karate style standard is not in navigation")

        archive = (ROOT / ARCHIVE).read_text(encoding="utf-8")
        if "АРХИВ — НЕ НОРМАТИВ KUNGEN" not in archive:
            errors.append(f"{ARCHIVE}: comparative research must carry the archive-only notice")

    except (OSError, KeyError, ValueError, TypeError) as exc:
        errors.append(str(exc))

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"FAILED: {len(errors)} karate-scope issue(s).", file=sys.stderr)
        return 1

    print(
        "OK: KUNGEN style profile, karate-only curriculum, taxonomy, "
        "100 Renkei forms, active documentation and archive boundary agree."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
