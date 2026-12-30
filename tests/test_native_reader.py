from __future__ import annotations

from pathlib import Path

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


def test_native_reader_uses_the_canonical_quiet_prism_brand_tokens() -> None:
    import json
    from kungen_app import ACCENT, ACCENT_INK, BG, LINE, MUTED, PANEL_ALT, TEXT

    tokens = json.loads((ROOT / "data" / "brand-tokens.json").read_text(encoding="utf-8"))
    palette = tokens["palette"]
    assert tokens["brand"] == "KUNGEN"
    assert tokens["direction"] == "KUNGEN Quiet Prism"
    assert ACCENT == palette["CLR-CORE-01"]["hex"]
    assert BG == palette["CLR-CORE-03"]["hex"]
    assert TEXT == palette["CLR-CORE-04"]["hex"]
    assert LINE == palette["CLR-CORE-02"]["hex"]
    assert MUTED == palette["CLR-NEUTRAL-01"]["hex"]
    assert PANEL_ALT == palette["CLR-NEUTRAL-02"]["hex"]
    assert ACCENT_INK == palette["CLR-CORE-03"]["hex"]
