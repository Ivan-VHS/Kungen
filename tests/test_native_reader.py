from __future__ import annotations

from pathlib import Path

import kungen_app
from kungen_app import DOCS_ROOT, ROOT, _inside_docs, all_markdown_pages, load_navigation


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



def test_load_state_discards_invalid_and_non_corpus_paths(monkeypatch, tmp_path: Path) -> None:
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "index.md").write_text("# Handbook\\n", encoding="utf-8")
    state_path = tmp_path / "config" / "reader-state.v1.json"
    state_path.parent.mkdir()
    state_path.write_text(
        '{"bookmarks":["index.md","../private.md","index.md",7],'
        '"recent":"index.md"}',
        encoding="utf-8",
    )
    monkeypatch.setattr(kungen_app, "DOCS_ROOT", docs.resolve())
    monkeypatch.setattr(kungen_app, "STATE_PATH", state_path)

    assert kungen_app.load_state() == {
        "bookmarks": ["index.md"],
        "recent": [],
    }


def test_save_state_persists_only_canonical_unique_pages(monkeypatch, tmp_path: Path) -> None:
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "index.md").write_text("# Handbook\\n", encoding="utf-8")
    (docs / "lesson.md").write_text("# Lesson\\n", encoding="utf-8")
    state_root = tmp_path / "config"
    state_path = state_root / "reader-state.v1.json"
    monkeypatch.setattr(kungen_app, "DOCS_ROOT", docs.resolve())
    monkeypatch.setattr(kungen_app, "STATE_ROOT", state_root)
    monkeypatch.setattr(kungen_app, "STATE_PATH", state_path)

    kungen_app.save_state({
        "bookmarks": ["lesson.md", "../outside.md", "lesson.md"],
        "recent": ["index.md", "missing.md", "index.md"],
        "unexpected": ["ignored"],
    })

    import json
    assert json.loads(state_path.read_text(encoding="utf-8")) == {
        "bookmarks": ["lesson.md"],
        "recent": ["index.md"],
    }
    assert not state_path.with_suffix(".tmp").exists()
