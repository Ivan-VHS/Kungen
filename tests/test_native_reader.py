from __future__ import annotations

import json
from pathlib import Path

from kungen_app import DOCS_ROOT, ROOT, _inside_docs, all_markdown_pages, load_navigation, load_state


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

def test_reader_state_discards_unsafe_missing_and_duplicate_pages(monkeypatch, tmp_path) -> None:
    state_path = tmp_path / "reader-state.v1.json"
    state_path.write_text(json.dumps({
        "bookmarks": ["index.md", "../README.md", "index.md", "missing.md", 42],
        "recent": ["method/technique-library.md", "../../etc/passwd"],
        "unexpected": {"remote_sync": True},
    }), encoding="utf-8")
    monkeypatch.setattr("kungen_app.STATE_PATH", state_path)

    state = load_state()

    assert state == {
        "bookmarks": ["index.md"],
        "recent": ["method/technique-library.md"],
    }


def test_reader_state_rejects_oversized_files(monkeypatch, tmp_path) -> None:
    state_path = tmp_path / "reader-state.v1.json"
    state_path.write_text(" " * (64 * 1024 + 1), encoding="utf-8")
    monkeypatch.setattr("kungen_app.STATE_PATH", state_path)

    assert load_state() == {"bookmarks": [], "recent": []}
