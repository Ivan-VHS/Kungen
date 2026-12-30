from __future__ import annotations

import json
import re
from pathlib import Path

from kungen_app import (
    DOCS_ROOT, ROOT, _inside_docs, all_markdown_pages, load_navigation,
    load_reader_palette, load_technique_catalog,
)


def _walk(nodes):
    for node in nodes:
        if node.get("path"):
            yield node["path"]
        yield from _walk(node.get("children", []))


def test_navigation_is_loaded_from_the_canonical_mkdocs_config() -> None:
    navigation = load_navigation()
    paths = set(_walk(navigation))
    assert "index.md" in paths
    assert "method/technique-library.md" in paths
    assert "safety/safeguarding.md" in paths


def test_every_navigation_path_resolves_inside_the_docs_root() -> None:
    for relative in _walk(load_navigation()):
        resolved = _inside_docs(relative)
        assert resolved is not None
        assert resolved.is_relative_to(DOCS_ROOT)
        assert resolved.suffix == ".md"


def test_reader_search_index_covers_the_full_markdown_corpus() -> None:
    pages = all_markdown_pages()
    assert len(pages) >= 80
    assert all(path.is_relative_to(DOCS_ROOT) for path in pages)


def test_reader_rejects_paths_outside_docs() -> None:
    assert _inside_docs("../README.md") is None
    assert _inside_docs("../../etc/passwd") is None
    assert _inside_docs("missing-page.md") is None


def test_native_reader_is_not_a_webview_or_html_runtime() -> None:
    source = (ROOT / "kungen_app.py").read_text(encoding="utf-8")
    assert "tkinter" in source
    assert "Treeview" in source
    assert "Text(" in source
    assert "QWebEngine" not in source
    assert "WebView" not in source
    assert "http.server" not in source


def test_native_reader_palette_comes_from_canonical_brand_tokens() -> None:
    tokens = json.loads((ROOT / "data" / "brand-tokens.json").read_text(encoding="utf-8"))
    source = tokens["palette"]
    palette = load_reader_palette()
    expected = {
        "canvas": "CLR-CORE-03",
        "panel": "CLR-CORE-03",
        "panel_alt": "CLR-NEUTRAL-02",
        "line": "CLR-CORE-02",
        "text": "CLR-CORE-04",
        "muted": "CLR-NEUTRAL-01",
        "accent": "CLR-CORE-01",
        "accent_ink": "CLR-CORE-03",
        "hover": "CLR-CORE-02",
        "selected": "CLR-NEUTRAL-02",
    }
    assert palette == {
        role: source[token_id]["hex"].upper()
        for role, token_id in expected.items()
    }
    app_source = (ROOT / "kungen_app.py").read_text(encoding="utf-8")
    assert not re.search(r"#[0-9A-Fa-f]{6}\b", app_source)


def test_technique_registry_loads_real_candidate_records_without_promotion() -> None:
    items = load_technique_catalog()
    assert len(items) >= 150
    assert len({item["id"] for item in items}) == len(items)
    assert all(item["status"] == "candidate" for item in items)
    assert all(item["practice"] for item in items)
    assert all(item["note"].strip() for item in items)


def test_technique_registry_rejects_duplicate_record_ids(tmp_path: Path) -> None:
    payload = json.loads((ROOT / "data" / "technique-catalog.json").read_text(encoding="utf-8"))
    payload["items"].append(dict(payload["items"][0]))
    invalid = tmp_path / "duplicate-techniques.json"
    invalid.write_text(json.dumps(payload), encoding="utf-8")
    try:
        load_technique_catalog(invalid)
    except RuntimeError as exc:
        assert "duplicate ID" in str(exc)
    else:
        raise AssertionError("duplicate technique IDs must be rejected")
