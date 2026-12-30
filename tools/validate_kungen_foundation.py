from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "data" / "technique-catalog.json"
MAP_PATH = ROOT / "data" / "karate" / "kungen-foundation-curriculum.v1.json"
DOC_PATH = ROOT / "docs" / "method" / "kungen-movement-atlas.md"
HUMAN_POLICY_PATH = ROOT / "docs" / "safety" / "human-capability-constitution.md"


def fail(message: str) -> None:
    raise SystemExit(f"KUNGEN foundation validation failed: {message}")


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        fail(f"cannot read {path.relative_to(ROOT)}: {error}")


def main() -> int:
    catalog = load_json(CATALOG_PATH)
    curriculum = load_json(MAP_PATH)

    if catalog.get("system") != "Kungen":
        fail("technique catalogue belongs to an unexpected system")
    if curriculum.get("schema") != "kungen.foundation-curriculum.v1":
        fail("unexpected foundation curriculum schema")

    items = catalog.get("items")
    if not isinstance(items, list) or not items:
        fail("technique catalogue has no items")

    ids = [item.get("id") for item in items]
    if any(not isinstance(value, str) or not value for value in ids):
        fail("every technique record must have a non-empty ID")
    if len(ids) != len(set(ids)):
        fail("duplicate technique IDs")

    categories = {item.get("category") for item in items}
    terms = [item.get("term") for item in items if item.get("term")]
    if len(terms) != len(set(terms)):
        fail("duplicate non-empty technique terms")

    item_by_id = {item["id"]: item for item in items}
    profiles = curriculum.get("profiles")
    if not isinstance(profiles, list) or len(profiles) != 3:
        fail("exactly three pedagogical profiles are required")

    profile_ids: set[str] = set()
    for profile in profiles:
        profile_id = profile.get("id")
        if not profile_id or profile_id in profile_ids:
            fail(f"missing or duplicate profile ID: {profile_id!r}")
        profile_ids.add(profile_id)
        for technique_id in profile.get("technique_ids", []):
            if technique_id not in item_by_id:
                fail(f"profile {profile_id} references missing technique {technique_id}")

    for group in curriculum.get("foundation_groups", []):
        for category in group.get("catalogue_categories", []):
            if category not in categories:
                fail(f"group {group.get('id')} references missing category {category}")
        for technique_id in group.get("primary_ids", []):
            if technique_id not in item_by_id:
                fail(f"group {group.get('id')} references missing technique {technique_id}")

    for stage in curriculum.get("stages", []):
        for technique_id in stage.get("technique_ids", []):
            if technique_id not in item_by_id:
                fail(f"stage {stage.get('id')} references missing technique {technique_id}")
        for relative_path in stage.get("required_reading", []):
            if not (ROOT / relative_path).is_file():
                fail(f"stage {stage.get('id')} references missing reading {relative_path}")

    if not DOC_PATH.is_file() or not HUMAN_POLICY_PATH.is_file():
        fail("movement atlas or human capability constitution is missing")

    for relative_path in curriculum.get("illustration_assets", []):
        if not (ROOT / relative_path).is_file():
            fail(f"missing illustration asset {relative_path}")

    markdown = DOC_PATH.read_text(encoding="utf-8")
    for relative_path in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", markdown):
        if relative_path.startswith(("https://", "http://", "data:")):
            continue
        target = (DOC_PATH.parent / relative_path.split("#", 1)[0]).resolve()
        if not target.is_file():
            fail(f"movement atlas references missing image {relative_path}")

    svg_paths = [
        ROOT / "docs" / "assets" / "illustrations" / "kungen-dachi-foundation.svg",
        ROOT / "docs" / "assets" / "editorial" / "kungen-three-movement-profiles.svg",
    ]
    for svg_path in svg_paths:
        try:
            root = ET.parse(svg_path).getroot()
        except (OSError, ET.ParseError) as error:
            fail(f"invalid SVG {svg_path.relative_to(ROOT)}: {error}")
        if not root.attrib.get("viewBox"):
            fail(f"SVG has no viewBox: {svg_path.relative_to(ROOT)}")
        tags = {node.tag.rsplit("}", 1)[-1] for node in root.iter()}
        if "title" not in tags or "desc" not in tags:
            fail(f"SVG needs title and desc: {svg_path.relative_to(ROOT)}")

    if curriculum.get("human_capability_policy") != "docs/safety/human-capability-constitution.md":
        fail("human capability policy reference is not canonical")

    print(
        "KUNGEN foundation atlas: OK "
        f"| {len(items)} catalogue entries "
        f"| {len(profiles)} profiles "
        f"| {len(curriculum.get('stages', []))} stages"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
