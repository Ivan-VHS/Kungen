"""Kungen native offline reader.

The Markdown corpus and mkdocs.yml remain the canonical source. This module
provides a native Tk/ttk reader; it does not render a website or start a server.
"""
from __future__ import annotations

import ctypes
import json
import os
import sys
import re
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk
from typing import Any

try:
    import yaml
except ImportError as exc:  # PyYAML is already a MkDocs runtime dependency.
    raise RuntimeError("Kungen Reader requires PyYAML from requirements.txt.") from exc


ROOT = Path(__file__).resolve().parent
DOCS_ROOT = (ROOT / "docs").resolve()
STATE_ROOT = Path.home() / ".config" / "kungen"
STATE_PATH = STATE_ROOT / "reader-state.v1.json"
MAX_STATE_BYTES = 64 * 1024
MAX_BOOKMARKS = 200
MAX_RECENT = 30

BG = "#0B0C0F"
PANEL = "#14161A"
PANEL_ALT = "#1B1E23"
LINE = "#343840"
TEXT = "#E9E6DF"
MUTED = "#A7A39A"
ACCENT = "#D7BD83"
ACCENT_INK = "#171610"


def _inside_docs(relative_path: str) -> Path | None:
    """Resolve a handbook-relative Markdown path without leaving the corpus."""
    if not isinstance(relative_path, str) or not relative_path:
        return None
    try:
        relative = Path(relative_path)
        if relative.is_absolute():
            return None
        candidate = (DOCS_ROOT / relative).resolve()
        candidate.relative_to(DOCS_ROOT)
    except (OSError, RuntimeError, ValueError):
        return None
    return candidate if candidate.is_file() and candidate.suffix.lower() == ".md" else None


def _clean_state_paths(value: Any, limit: int) -> list[str]:
    """Keep only unique, existing handbook pages from persisted reader state."""
    if not isinstance(value, list):
        return []
    cleaned: list[str] = []
    seen: set[str] = set()
    for item in value:
        if not isinstance(item, str):
            continue
        path = _inside_docs(item)
        if path is None:
            continue
        relative = path.relative_to(DOCS_ROOT).as_posix()
        if relative in seen:
            continue
        seen.add(relative)
        cleaned.append(relative)
        if len(cleaned) >= limit:
            break
    return cleaned


def normalize_reader_state(payload: Any) -> dict[str, list[str]]:
    """Validate the version-1 reader state and discard stale or unsafe paths."""
    if not isinstance(payload, dict):
        payload = {}
    return {
        "bookmarks": _clean_state_paths(payload.get("bookmarks"), 200),
        "recent": _clean_state_paths(payload.get("recent"), 30),
    }


class _MkDocsReaderLoader(yaml.SafeLoader):
    """Safe YAML loader that understands MkDocs' data-only !ENV tag."""


def _load_mkdocs_environment(loader: _MkDocsReaderLoader, node: yaml.Node) -> Any:
    if isinstance(node, yaml.SequenceNode):
        return loader.construct_sequence(node)
    if isinstance(node, yaml.ScalarNode):
        return loader.construct_scalar(node)
    return None


_MkDocsReaderLoader.add_constructor("!ENV", _load_mkdocs_environment)


def load_navigation() -> list[dict[str, Any]]:
    """Read the canonical MkDocs navigation and discard unsafe/out-of-corpus paths."""
    config_path = ROOT / "mkdocs.yml"
    payload = yaml.load(config_path.read_text(encoding="utf-8"), Loader=_MkDocsReaderLoader)
    nav = payload.get("nav", []) if isinstance(payload, dict) else []
    result: list[dict[str, Any]] = []

    def visit(parent: list[dict[str, Any]], node: Any) -> None:
        if isinstance(node, str):
            page = _inside_docs(node)
            if page is not None:
                relative = page.relative_to(DOCS_ROOT).as_posix()
                parent.append({"title": page.stem.replace("-", " ").replace("_", " ").title(),
                               "path": relative, "children": []})
            return
        if isinstance(node, list):
            for child in node:
                visit(parent, child)
            return
        if isinstance(node, dict):
            for title, child in node.items():
                if isinstance(child, str):
                    page = _inside_docs(child)
                    if page is not None:
                        relative = page.relative_to(DOCS_ROOT).as_posix()
                        parent.append({"title": str(title), "path": relative, "children": []})
                else:
                    group = {"title": str(title), "path": None, "children": []}
                    parent.append(group)
                    visit(group["children"], child)

    visit(result, nav)
    return result


def all_markdown_pages() -> list[Path]:
    return sorted(path for path in DOCS_ROOT.rglob("*.md") if _inside_docs(path.relative_to(DOCS_ROOT).as_posix()))


def _safe_state_paths(values: Any, limit: int) -> list[str]:
    if not isinstance(values, list):
        return []
    result: list[str] = []
    seen: set[str] = set()
    for value in values:
        if not isinstance(value, str) or value in seen:
            continue
        page = _inside_docs(value)
        if page is None:
            continue
        relative = page.relative_to(DOCS_ROOT).as_posix()
        if relative not in seen:
            seen.add(relative)
            result.append(relative)
        if len(result) >= limit:
            break
    return result


def load_state() -> dict[str, Any]:
    try:
        if STATE_PATH.is_symlink() or STATE_PATH.stat().st_size > MAX_STATE_BYTES:
            return {"bookmarks": [], "recent": []}
        payload = json.loads(STATE_PATH.read_text(encoding="utf-8"))
        if isinstance(payload, dict):
            return {
                "bookmarks": _safe_state_paths(payload.get("bookmarks"), MAX_BOOKMARKS),
                "recent": _safe_state_paths(payload.get("recent"), MAX_RECENT),
            }
    except (OSError, UnicodeError, json.JSONDecodeError):
        return normalize_reader_state(None)
    return normalize_reader_state(payload)


def save_state(state: dict[str, Any]) -> None:
    """Persist a sanitized snapshot so invalid paths never become durable state."""
    STATE_ROOT.mkdir(parents=True, exist_ok=True)
    temporary = STATE_PATH.with_suffix(".tmp")
    safe_state = normalize_reader_state(state)
    temporary.write_text(
        json.dumps(safe_state, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    temporary.replace(STATE_PATH)


class KungenReader(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Kungen Reader · Native Handbook")
        self.geometry("1480x920")
        self.minsize(1040, 680)
        self.configure(bg=BG)
        self.navigation = load_navigation()
        self.pages = all_markdown_pages()
        self.page_by_id: dict[str, str] = {}
        self.state = load_state()
        self.current_path: str | None = None
        self.font_size = 11
        self._build_style()
        self._build_layout()
        self._populate_navigation()
        self._refresh_bookmarks()
        self._refresh_recent()
        self._show_welcome()

    def _build_style(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(".", background=BG, foreground=TEXT, font=("Segoe UI", 10))
        style.configure("TFrame", background=BG)
        style.configure("Panel.TFrame", background=PANEL)
        style.configure("TLabel", background=BG, foreground=TEXT)
        style.configure("Muted.TLabel", background=BG, foreground=MUTED)
        style.configure("TButton", background=PANEL_ALT, foreground=TEXT, padding=(10, 7), borderwidth=0)
        style.map("TButton", background=[("active", "#292D34")])
        style.configure("Accent.TButton", background=ACCENT, foreground=ACCENT_INK, padding=(12, 8), borderwidth=0)
        style.configure("Treeview", background=PANEL, fieldbackground=PANEL, foreground=TEXT,
                        rowheight=27, borderwidth=0)
        style.configure("Treeview.Heading", background=PANEL_ALT, foreground=ACCENT, relief="flat")
        style.map("Treeview", background=[("selected", "#3A3323")], foreground=[("selected", TEXT)])
        style.configure("TNotebook", background=BG, borderwidth=0)
        style.configure("TNotebook.Tab", background=PANEL_ALT, foreground=MUTED, padding=(10, 7))
        style.map("TNotebook.Tab", background=[("selected", PANEL)], foreground=[("selected", ACCENT)])

    def _build_layout(self) -> None:
        shell = ttk.Frame(self, padding=16)
        shell.pack(fill="both", expand=True)

        header = ttk.Frame(shell)
        header.pack(fill="x", pady=(0, 12))
        ttk.Label(header, text="KUNGEN", font=("Segoe UI Semibold", 22)).pack(side="left")
        ttk.Label(header, text="NATIVE HANDBOOK / OFFLINE READER",
                  foreground=ACCENT, font=("Consolas", 9, "bold")).pack(side="left", padx=(16, 0), pady=(8, 0))
        self.status = tk.StringVar(value=f"{len(self.pages)} Markdown pages · source corpus")
        ttk.Label(header, textvariable=self.status, style="Muted.TLabel").pack(side="right")

        toolbar = ttk.Frame(shell)
        toolbar.pack(fill="x", pady=(0, 10))
        ttk.Label(toolbar, text="SEARCH").pack(side="left", padx=(0, 8))
        self.query = tk.StringVar()
        entry = ttk.Entry(toolbar, textvariable=self.query)
        entry.pack(side="left", fill="x", expand=True, padx=(0, 8))
        entry.bind("<Return>", lambda _event: self.search_pages())
        ttk.Button(toolbar, text="Find", style="Accent.TButton", command=self.search_pages).pack(side="left", padx=(0, 8))
        ttk.Button(toolbar, text="All sections", command=self._populate_navigation).pack(side="left", padx=(0, 8))
        ttk.Button(toolbar, text="Bookmark", command=self.toggle_bookmark).pack(side="left", padx=(0, 8))
        ttk.Button(toolbar, text="−", width=3, command=lambda: self._change_font(-1)).pack(side="left", padx=(8, 3))
        ttk.Button(toolbar, text="+", width=3, command=lambda: self._change_font(1)).pack(side="left")

        panes = ttk.Panedwindow(shell, orient="horizontal")
        panes.pack(fill="both", expand=True)
        left = ttk.Frame(panes, style="Panel.TFrame", padding=8)
        right = ttk.Frame(panes, style="Panel.TFrame", padding=12)
        panes.add(left, weight=2)
        panes.add(right, weight=5)

        self.nav_tabs = ttk.Notebook(left)
        self.nav_tabs.pack(fill="both", expand=True)
        sections_tab = ttk.Frame(self.nav_tabs)
        search_tab = ttk.Frame(self.nav_tabs)
        bookmark_tab = ttk.Frame(self.nav_tabs)
        recent_tab = ttk.Frame(self.nav_tabs)
        self.nav_tabs.add(sections_tab, text="Sections")
        self.nav_tabs.add(search_tab, text="Search")
        self.nav_tabs.add(bookmark_tab, text="Bookmarks")
        self.nav_tabs.add(recent_tab, text="Recent")

        self.section_tree = self._tree(sections_tab)
        self.section_tree.bind("<<TreeviewSelect>>", self._on_tree_select)
        self.search_tree = self._tree(search_tab)
        self.search_tree.bind("<<TreeviewSelect>>", self._on_search_select)
        self.bookmark_tree = self._tree(bookmark_tab)
        self.bookmark_tree.bind("<<TreeviewSelect>>", self._on_bookmark_select)
        self.recent_tree = self._tree(recent_tab)
        self.recent_tree.bind("<<TreeviewSelect>>", self._on_recent_select)

        title_row = ttk.Frame(right, style="Panel.TFrame")
        title_row.pack(fill="x", pady=(0, 8))
        self.page_title = tk.StringVar(value="Kungen Reader")
        ttk.Label(title_row, textvariable=self.page_title,
                  font=("Segoe UI Semibold", 18), foreground=ACCENT,
                  style="Panel.TLabel").pack(side="left")
        self.page_path = tk.StringVar(value="Choose a section from the handbook.")
        ttk.Label(right, textvariable=self.page_path, style="Muted.TLabel").pack(anchor="w", pady=(0, 10))

        reading_frame = ttk.Frame(right, style="Panel.TFrame")
        reading_frame.pack(fill="both", expand=True)
        self.reader = tk.Text(
            reading_frame, wrap="word", undo=False, relief="flat", borderwidth=0,
            bg=PANEL, fg=TEXT, insertbackground=ACCENT, padx=20, pady=18,
            font=("Segoe UI", self.font_size), spacing1=3, spacing3=5,
        )
        scroll = ttk.Scrollbar(reading_frame, orient="vertical", command=self.reader.yview)
        self.reader.configure(yscrollcommand=scroll.set)
        self.reader.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        self._configure_text_tags()
        self.reader.configure(state="disabled")

        footer = ttk.Frame(shell)
        footer.pack(fill="x", pady=(8, 0))
        ttk.Label(footer, text="Source: docs/ · canonical Markdown · read-only projection",
                  style="Muted.TLabel").pack(side="left")
        ttk.Button(footer, text="Open source file…", command=self.open_source_file).pack(side="right")

        self.bind("<Control-f>", lambda _event: self._focus_search())
        self.bind("<Control-b>", lambda _event: self.toggle_bookmark())
        self.bind("<Control-plus>", lambda _event: self._change_font(1))
        self.bind("<Control-minus>", lambda _event: self._change_font(-1))

    @staticmethod
    def _tree(parent: ttk.Frame) -> ttk.Treeview:
        tree = ttk.Treeview(parent, columns=("path",), show="tree", selectmode="browse")
        tree.pack(fill="both", expand=True)
        return tree

    def _configure_text_tags(self) -> None:
        self.reader.tag_configure("h1", font=("Segoe UI Semibold", self.font_size + 11), foreground=ACCENT,
                                  spacing1=12, spacing3=14)
        self.reader.tag_configure("h2", font=("Segoe UI Semibold", self.font_size + 6), foreground=ACCENT,
                                  spacing1=12, spacing3=8)
        self.reader.tag_configure("h3", font=("Segoe UI Semibold", self.font_size + 3), foreground=TEXT,
                                  spacing1=10, spacing3=6)
        self.reader.tag_configure("body", font=("Segoe UI", self.font_size), foreground=TEXT)
        self.reader.tag_configure("muted", font=("Segoe UI", self.font_size - 1), foreground=MUTED)
        self.reader.tag_configure("bold", font=("Segoe UI", self.font_size, "bold"))
        self.reader.tag_configure("italic", font=("Segoe UI", self.font_size, "italic"))
        self.reader.tag_configure("code", font=("Cascadia Mono", max(8, self.font_size - 1)), foreground=ACCENT)
        self.reader.tag_configure("pre", font=("Cascadia Mono", max(8, self.font_size - 1)),
                                  foreground=TEXT, background=PANEL_ALT, lmargin1=16, lmargin2=16,
                                  rmargin=12, spacing1=5, spacing3=5)
        self.reader.tag_configure("quote", foreground=MUTED, lmargin1=18, lmargin2=18)
        self.reader.tag_configure("bullet", lmargin1=16, lmargin2=32)
        self.reader.tag_configure("link", foreground=ACCENT, underline=True)

    def _populate_navigation(self) -> None:
        self._clear_tree(self.section_tree)
        self.page_by_id.clear()

        def add(parent_id: str, nodes: list[dict[str, Any]]) -> None:
            for node in nodes:
                path = node.get("path")
                item_id = self.section_tree.insert(parent_id, "end", text=node["title"], values=(path or "",))
                if path:
                    self.page_by_id[item_id] = path
                add(item_id, node.get("children", []))

        add("", self.navigation)
        self.nav_tabs.select(0)

    @staticmethod
    def _clear_tree(tree: ttk.Treeview) -> None:
        for item in tree.get_children():
            tree.delete(item)

    def _on_tree_select(self, _event: object = None) -> None:
        selection = self.section_tree.selection()
        if selection:
            path = self.page_by_id.get(selection[0])
            if path:
                self.open_page(path)

    def _on_search_select(self, _event: object = None) -> None:
        selection = self.search_tree.selection()
        if selection:
            values = self.search_tree.item(selection[0], "values")
            if values:
                self.open_page(values[0])

    def _on_bookmark_select(self, _event: object = None) -> None:
        selection = self.bookmark_tree.selection()
        if selection:
            values = self.bookmark_tree.item(selection[0], "values")
            if values:
                self.open_page(values[0])

    def _on_recent_select(self, _event: object = None) -> None:
        selection = self.recent_tree.selection()
        if selection:
            values = self.recent_tree.item(selection[0], "values")
            if values:
                self.open_page(values[0])

    def open_page(self, relative_path: str) -> None:
        path = _inside_docs(relative_path)
        if path is None:
            self.status.set(f"Unavailable page: {relative_path}")
            return
        if path not in self.pages:
            self.status.set(f"Unavailable page: {relative_path}")
            return
        page_index = self.pages.index(path)
        if not _zig_validate_catalog_span(page_index, 1, len(self.pages)):
            self.status.set(f"Invalid catalog range: {relative_path}")
            return
        try:
            markdown = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            messagebox.showerror("Kungen Reader", f"Cannot read this page: {exc}", parent=self)
            return
        self.current_path = path.relative_to(DOCS_ROOT).as_posix()
        self.page_title.set(self._title_from_markdown(markdown, path.stem))
        self.page_path.set(self.current_path)
        self._render_markdown(markdown)
        recent = [item for item in self.state.get("recent", []) if item != self.current_path]
        self.state["recent"] = [self.current_path, *recent][:30]
        self._refresh_recent()
        self.status.set(f"Reading · {self.current_path}")

    @staticmethod
    def _title_from_markdown(markdown: str, fallback: str) -> str:
        for line in markdown.splitlines():
            if line.startswith("# "):
                return line[2:].strip()
        return fallback.replace("-", " ").replace("_", " ").title()

    def _render_inline(self, line: str, tag: str = "body") -> None:
        pattern = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`|\[[^]]+\]\([^)]+\))")
        cursor = 0
        for match in pattern.finditer(line):
            if match.start() > cursor:
                self.reader.insert("end", line[cursor:match.start()], tag)
            token = match.group(0)
            if token.startswith("**"):
                self.reader.insert("end", token[2:-2], "bold")
            elif token.startswith("*"):
                self.reader.insert("end", token[1:-1], "italic")
            elif token.startswith("`"):
                self.reader.insert("end", token[1:-1], "code")
            else:
                label = re.match(r"\[([^]]+)\]", token).group(1)
                self.reader.insert("end", label, "link")
            cursor = match.end()
        if cursor < len(line):
            self.reader.insert("end", line[cursor:], tag)

    def _render_markdown(self, markdown: str) -> None:
        self.reader.configure(state="normal")
        self.reader.delete("1.0", "end")
        in_code = False
        for raw in markdown.splitlines():
            line = raw.rstrip()
            stripped = line.strip()
            if stripped.startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                self.reader.insert("end", line + "\n", "pre")
            elif not stripped:
                self.reader.insert("end", "\n", "body")
            elif stripped.startswith("# "):
                self._render_inline(stripped[2:], "h1")
                self.reader.insert("end", "\n\n", "h1")
            elif stripped.startswith("## "):
                self._render_inline(stripped[3:], "h2")
                self.reader.insert("end", "\n\n", "h2")
            elif stripped.startswith("### "):
                self._render_inline(stripped[4:], "h3")
                self.reader.insert("end", "\n", "h3")
            elif stripped.startswith(">"):
                self._render_inline(stripped.lstrip("> "), "quote")
                self.reader.insert("end", "\n", "quote")
            elif re.match(r"^[-*+]\s+", stripped):
                self.reader.insert("end", "• ", "bullet")
                self._render_inline(re.sub(r"^[-*+]\s+", "", stripped), "body")
                self.reader.insert("end", "\n", "bullet")
            elif re.match(r"^\d+\.\s+", stripped):
                self._render_inline(stripped, "body")
                self.reader.insert("end", "\n", "body")
            elif stripped.startswith("|"):
                self.reader.insert("end", stripped + "\n", "code")
            else:
                self._render_inline(line, "body")
                self.reader.insert("end", "\n", "body")
        if in_code:
            self.reader.insert("end", "\n", "muted")
        self.reader.configure(state="disabled")
        self.reader.yview_moveto(0)

    def search_pages(self) -> None:
        query = self.query.get().strip().casefold()
        self._clear_tree(self.search_tree)
        if not query:
            self.status.set("Enter a term to search the Markdown corpus.")
            return
        found = 0
        for path in self.pages:
            try:
                content = path.read_text(encoding="utf-8")
            except (OSError, UnicodeError):
                continue
            title = self._title_from_markdown(content, path.stem)
            if query in title.casefold() or query in content.casefold():
                snippet = next((line.strip() for line in content.splitlines()
                                if query in line.casefold()), "")
                snippet = re.sub(r"^#+\s*", "", snippet)[:120]
                relative = path.relative_to(DOCS_ROOT).as_posix()
                self.search_tree.insert("", "end", text=f"{title} — {snippet}", values=(relative,))
                found += 1
        self.nav_tabs.select(1)
        self.status.set(f"{found} matching pages · offline search")

    def toggle_bookmark(self) -> None:
        if not self.current_path:
            self.status.set("Open a page before bookmarking it.")
            return
        bookmarks = list(self.state.get("bookmarks", []))
        if self.current_path in bookmarks:
            bookmarks.remove(self.current_path)
            self.status.set("Bookmark removed.")
        else:
            bookmarks.insert(0, self.current_path)
            self.status.set("Bookmark saved.")
        self.state["bookmarks"] = bookmarks[:200]
        save_state(self.state)
        self._refresh_bookmarks()

    def _refresh_bookmarks(self) -> None:
        self._clear_tree(self.bookmark_tree)
        for relative in self.state.get("bookmarks", []):
            path = _inside_docs(relative)
            if path is not None:
                self.bookmark_tree.insert("", "end", text=self._title_from_markdown(path.read_text(encoding="utf-8"), path.stem),
                                          values=(relative,))

    def _refresh_recent(self) -> None:
        self._clear_tree(self.recent_tree)
        for relative in self.state.get("recent", []):
            path = _inside_docs(relative)
            if path is not None:
                self.recent_tree.insert("", "end", text=self._title_from_markdown(path.read_text(encoding="utf-8"), path.stem),
                                        values=(relative,))

    def _change_font(self, delta: int) -> None:
        self.font_size = max(9, min(20, self.font_size + delta))
        self.reader.configure(font=("Segoe UI", self.font_size))
        self._configure_text_tags()
        if self.current_path:
            self.open_page(self.current_path)

    def open_source_file(self) -> None:
        if not self.current_path:
            return
        path = _inside_docs(self.current_path)
        if path is None:
            return
        selected = filedialog.askopenfilename(
            title="Choose a related Markdown source",
            initialdir=str(path.parent),
            filetypes=(("Markdown", "*.md"), ("All files", "*.*")),
            parent=self,
        )
        if selected:
            try:
                candidate = Path(selected).resolve().relative_to(DOCS_ROOT).as_posix()
            except ValueError:
                messagebox.showerror("Kungen Reader", "The selected source must stay inside docs/.", parent=self)
                return
            self.open_page(candidate)

    def _show_welcome(self) -> None:
        welcome = (
            "# Kungen Digital Handbook\n\n"
            "The native, offline-first reader for the canonical Kungen Markdown corpus.\n\n"
            "Choose a section, search the whole handbook, or open a bookmark.\n\n"
            "Source pages are read-only projections: this reader never edits curriculum, "
            "technique definitions, source attribution, or safety guidance."
        )
        self.page_title.set("Kungen Digital Handbook")
        self.page_path.set(f"{len(self.pages)} pages · {len(self.navigation)} top-level sections")
        self._render_markdown(welcome)

    def _focus_search(self) -> None:
        self.query.set("")
        self.search_entry.focus_set()
        self.search_entry.selection_range(0, "end")

    def on_close(self) -> None:
        save_state(self.state)
        self.destroy()


def main() -> int:
    app = KungenReader()
    app.protocol("WM_DELETE_WINDOW", app.on_close)
    app.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
