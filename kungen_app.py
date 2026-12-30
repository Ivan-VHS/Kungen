"""Kungen native offline reader.

The Markdown corpus and mkdocs.yml remain the canonical source. This module
provides a native Tk/ttk reader; it does not render a website or start a server.
"""
from __future__ import annotations

import csv
import json
import os
import re
import sys
import tkinter as tk
from datetime import date, datetime
from uuid import uuid4
from pathlib import Path
from tkinter import filedialog, messagebox, ttk
from typing import Any

try:
    import yaml
except ImportError as exc:  # PyYAML is already a MkDocs runtime dependency.
    raise RuntimeError("Kungen Reader requires PyYAML from requirements.txt.") from exc


ROOT = Path(__file__).resolve().parent
DOCS_ROOT = (ROOT / "docs").resolve()
def _state_root() -> Path:
    if os.name == "nt":
        base = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
    elif sys.platform == "darwin":
        base = Path.home() / "Library" / "Application Support"
    else:
        base = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    return base / "Kungen"


STATE_ROOT = _state_root()
STATE_PATH = STATE_ROOT / "reader-state.v1.json"
TECHNIQUE_CATALOG_PATH = ROOT / "data" / "technique-catalog.json"
JOURNAL_LIMIT = 500

CATEGORY_LABELS = {
    "stance": "Стойки",
    "hand-technique": "Удары руками",
    "striking-technique": "Ударные действия",
    "defense": "Защита",
    "kick": "Удары ногами",
    "movement": "Перемещения",
    "distance": "Дистанция",
    "grappling-principle": "Принципы борьбы",
    "falling": "Падения",
    "throw-category": "Бросковые категории",
    "movement-transition": "Переходы движения",
    "guard-frame-study": "Этюды защитной рамки",
    "knee-chamber": "Положение колена",
    "pivot-transition": "Поворотные переходы",
    "low-position-recovery": "Возврат из низкого положения",
    "level-rhythm": "Ритм уровней",
    "footwork-transition": "Переходы работы ног",
    "level-transition": "Переходы уровня",
    "coordination-study": "Координационные этюды",
    "recovery-control": "Контроль восстановления",
    "rhythm-study": "Ритмические этюды",
}

PRACTICE_LABELS = {
    "instructor_review": "Очная проверка преподавателем",
    "solo_non_contact_after_instruction": "Самостоятельно только бесконтактно и после обучения",
    "instructor_only": "Только под руководством преподавателя",
    "solo_safe_low_amplitude": "Самостоятельно, безопасная малая амплитуда",
    "theory_and_instructor": "Теория и занятия с преподавателем",
}

def load_reader_palette() -> dict[str, str]:
    """Load the native reader palette from Kungen's canonical brand tokens."""
    token_path = ROOT / "data" / "brand-tokens.json"
    try:
        payload = json.loads(token_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Kungen brand tokens could not be loaded: {token_path}") from exc

    source = payload.get("palette") if isinstance(payload, dict) else None
    if not isinstance(source, dict):
        raise RuntimeError("Kungen brand tokens must contain a palette object.")

    token_map = {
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
    colors: dict[str, str] = {}
    for role, token_id in token_map.items():
        token = source.get(token_id)
        value = token.get("hex") if isinstance(token, dict) else None
        if not isinstance(value, str) or re.fullmatch(r"#[0-9A-Fa-f]{6}", value) is None:
            raise RuntimeError(f"Kungen brand token {token_id} has no valid six-digit hex color.")
        colors[role] = value.upper()
    return colors


READER_PALETTE = load_reader_palette()
BG = READER_PALETTE["canvas"]
PANEL = READER_PALETTE["panel"]
PANEL_ALT = READER_PALETTE["panel_alt"]
LINE = READER_PALETTE["line"]
TEXT = READER_PALETTE["text"]
MUTED = READER_PALETTE["muted"]
ACCENT = READER_PALETTE["accent"]
ACCENT_INK = READER_PALETTE["accent_ink"]
HOVER = READER_PALETTE["hover"]
SELECTED = READER_PALETTE["selected"]


def _inside_docs(relative_path: str) -> Path | None:
    candidate = (DOCS_ROOT / relative_path).resolve()
    try:
        candidate.relative_to(DOCS_ROOT)
    except ValueError:
        return None
    return candidate if candidate.is_file() and candidate.suffix.lower() == ".md" else None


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


def load_technique_catalog(path: Path | None = None) -> list[dict[str, Any]]:
    """Load the canonical technique catalogue without promoting candidate entries."""
    catalog_path = path or TECHNIQUE_CATALOG_PATH
    try:
        payload = json.loads(catalog_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Kungen technique catalogue could not be loaded: {catalog_path}") from exc

    if not isinstance(payload, dict) or payload.get("schema_version") != 1:
        raise RuntimeError("Kungen technique catalogue has an unsupported schema version.")
    if payload.get("system") != "Kungen" or not isinstance(payload.get("items"), list):
        raise RuntimeError("Kungen technique catalogue has an invalid root contract.")

    required = ("id", "category", "name_ru", "practice", "status", "language_status", "note")
    seen: set[str] = set()
    items: list[dict[str, Any]] = []
    for index, raw in enumerate(payload["items"]):
        if not isinstance(raw, dict) or any(key not in raw for key in required):
            raise RuntimeError(f"Kungen technique catalogue item {index} is incomplete.")
        item_id = raw.get("id")
        if not isinstance(item_id, str) or re.fullmatch(r"KUN-[A-Z]{2}-[0-9]{3}", item_id) is None:
            raise RuntimeError(f"Kungen technique catalogue item {index} has an invalid ID.")
        if item_id in seen:
            raise RuntimeError(f"Kungen technique catalogue contains duplicate ID {item_id}.")
        seen.add(item_id)
        if any(not isinstance(raw.get(key), str) or not raw[key].strip()
               for key in ("category", "name_ru", "practice", "status", "language_status", "note")):
            raise RuntimeError(f"Kungen technique catalogue item {item_id} has an empty required value.")
        term = raw.get("term")
        if term is not None and not isinstance(term, str):
            raise RuntimeError(f"Kungen technique catalogue term for {item_id} must be text or null.")
        items.append(dict(raw))
    if not items:
        raise RuntimeError("Kungen technique catalogue is empty.")
    return items


def load_state() -> dict[str, Any]:
    defaults: dict[str, Any] = {"version": 1, "bookmarks": [], "recent": [], "journal": []}
    try:
        payload = json.loads(STATE_PATH.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            return defaults
        for key in ("bookmarks", "recent", "journal"):
            value = payload.get(key, [])
            defaults[key] = value if isinstance(value, list) else []
        defaults["bookmarks"] = [item for item in defaults["bookmarks"] if isinstance(item, str)]
        defaults["recent"] = [item for item in defaults["recent"] if isinstance(item, str)]
        defaults["journal"] = [
            item for item in defaults["journal"]
            if isinstance(item, dict)
            and all(isinstance(item.get(key), str) for key in ("id", "date", "topic", "technique_id", "note"))
            and (item.get("minutes") is None or (
                isinstance(item.get("minutes"), int) and not isinstance(item.get("minutes"), bool)
            ))
        ][:JOURNAL_LIMIT]
        return defaults
    except (OSError, UnicodeError, json.JSONDecodeError):
        return defaults


def save_state(state: dict[str, Any]) -> None:
    STATE_ROOT.mkdir(parents=True, exist_ok=True)
    temporary = STATE_PATH.with_suffix(".tmp")
    try:
        temporary.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temporary.replace(STATE_PATH)
    finally:
        temporary.unlink(missing_ok=True)


class KungenReader(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Kungen Learning Studio · Offline Karate Handbook")
        self.geometry("1480x920")
        self.minsize(1040, 680)
        self.configure(bg=BG)
        self.navigation = load_navigation()
        self.pages = all_markdown_pages()
        self.technique_catalog = load_technique_catalog()
        self.techniques_by_id = {item["id"]: item for item in self.technique_catalog}
        self.page_by_id: dict[str, str] = {}
        self.state = load_state()
        self.current_path: str | None = None
        self.font_size = 11

        self.workspace_tabs = ttk.Notebook(self)
        self.workspace_tabs.pack(fill="both", expand=True, padx=12, pady=12)
        self.overview_tab = ttk.Frame(self.workspace_tabs)
        self.handbook_tab = ttk.Frame(self.workspace_tabs)
        self.technique_tab = ttk.Frame(self.workspace_tabs)
        self.journal_tab = ttk.Frame(self.workspace_tabs)
        self.workspace_tabs.add(self.overview_tab, text="Обзор")
        self.workspace_tabs.add(self.handbook_tab, text="Учебник")
        self.workspace_tabs.add(self.technique_tab, text="Каталог техник")
        self.workspace_tabs.add(self.journal_tab, text="Журнал практики")

        self._build_style()
        self._build_layout()
        self._build_overview()
        self._build_technique_library()
        self._build_journal()
        self._populate_navigation()
        self._refresh_bookmarks()
        self._refresh_recent()
        self._refresh_journal()
        self._show_welcome()
        self.workspace_tabs.select(self.overview_tab)

    def _build_style(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(".", background=BG, foreground=TEXT, font=("Segoe UI", 10))
        style.configure("TFrame", background=BG)
        style.configure("Panel.TFrame", background=PANEL)
        style.configure("TLabel", background=BG, foreground=TEXT)
        style.configure("Muted.TLabel", background=BG, foreground=MUTED)
        style.configure("TButton", background=PANEL_ALT, foreground=TEXT, padding=(10, 7), borderwidth=0)
        style.map("TButton", background=[("active", HOVER)])
        style.configure("Accent.TButton", background=ACCENT, foreground=ACCENT_INK, padding=(12, 8), borderwidth=0)
        style.configure("Treeview", background=PANEL, fieldbackground=PANEL, foreground=TEXT,
                        rowheight=27, borderwidth=0)
        style.configure("Treeview.Heading", background=PANEL_ALT, foreground=ACCENT, relief="flat")
        style.map("Treeview", background=[("selected", SELECTED)], foreground=[("selected", TEXT)])
        style.configure("TNotebook", background=BG, borderwidth=0)
        style.configure("TNotebook.Tab", background=PANEL_ALT, foreground=MUTED, padding=(10, 7))
        style.map("TNotebook.Tab", background=[("selected", PANEL)], foreground=[("selected", ACCENT)])

    def _build_layout(self) -> None:
        shell = ttk.Frame(self.handbook_tab, padding=16)
        shell.pack(fill="both", expand=True)

        header = ttk.Frame(shell)
        header.pack(fill="x", pady=(0, 12))
        ttk.Label(header, text="KUNGEN", font=("Segoe UI Semibold", 22)).pack(side="left")
        ttk.Label(header, text="LEARNING STUDIO / HANDBOOK · TECHNIQUE LIBRARY · STUDY JOURNAL",
                  foreground=ACCENT, font=("Consolas", 9, "bold")).pack(side="left", padx=(16, 0), pady=(8, 0))
        self.status = tk.StringVar(value=f"{len(self.pages)} Markdown pages · source corpus")
        ttk.Label(header, textvariable=self.status, style="Muted.TLabel").pack(side="right")

        toolbar = ttk.Frame(shell)
        toolbar.pack(fill="x", pady=(0, 10))
        ttk.Label(toolbar, text="SEARCH").pack(side="left", padx=(0, 8))
        self.query = tk.StringVar()
        entry = ttk.Entry(toolbar, textvariable=self.query)
        self.search_entry = entry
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
        self.page_title = tk.StringVar(value="Kungen Learning Studio")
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
        try:
            markdown = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            messagebox.showerror("Kungen Learning Studio", f"Cannot read this page: {exc}", parent=self)
            return
        self.current_path = path.relative_to(DOCS_ROOT).as_posix()
        if hasattr(self, "workspace_tabs"):
            self.workspace_tabs.select(self.handbook_tab)
        self.page_title.set(self._title_from_markdown(markdown, path.stem))
        self.page_path.set(self.current_path)
        self._render_markdown(markdown)
        recent = [item for item in self.state.get("recent", []) if item != self.current_path]
        self.state["recent"] = [self.current_path, *recent][:30]
        self._refresh_recent()
        try:
            save_state(self.state)
        except OSError:
            self.status.set(f"Reading · {self.current_path} · recent history not saved")
        else:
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
        try:
            save_state(self.state)
        except OSError as exc:
            messagebox.showerror("Kungen Learning Studio", f"Bookmark could not be saved: {exc}", parent=self)
        self._refresh_bookmarks()
        self._refresh_overview_stats()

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


    def _build_overview(self) -> None:
        page = ttk.Frame(self.overview_tab, padding=28)
        page.pack(fill="both", expand=True)
        page.columnconfigure(0, weight=1)
        page.columnconfigure(1, weight=1)

        ttk.Label(page, text="KUNGEN", font=("Segoe UI Semibold", 30),
                  foreground=ACCENT).grid(row=0, column=0, sticky="w")
        ttk.Label(page, text="LEARNING STUDIO  /  KARATE HANDBOOK & PRACTICE",
                  font=("Consolas", 10, "bold"), foreground=MUTED).grid(
                      row=1, column=0, sticky="w", pady=(2, 20))
        ttk.Label(
            page,
            text=("Единое офлайн-пространство для чтения канонического учебника, "
                  "изучения каталога техник и ведения личного журнала занятий."),
            wraplength=900, font=("Segoe UI", 12),
        ).grid(row=2, column=0, columnspan=2, sticky="w", pady=(0, 22))

        self.overview_stat_vars: dict[str, tk.StringVar] = {}
        stats = (
            ("pages", "СТРАНИЦЫ УЧЕБНИКА", len(self.pages)),
            ("techniques", "ЗАПИСИ КАТАЛОГА", len(self.technique_catalog)),
            ("bookmarks", "ЗАКЛАДКИ", len(self.state.get("bookmarks", []))),
            ("journal", "ЗАПИСИ ПРАКТИКИ", len(self.state.get("journal", []))),
        )
        for index, (key, caption, value) in enumerate(stats):
            card = ttk.Frame(page, style="Panel.TFrame", padding=18)
            card.grid(row=3, column=index % 2, sticky="ew", padx=(0, 10) if index % 2 == 0 else (10, 0),
                      pady=(0, 12))
            ttk.Label(card, text=caption, foreground=MUTED,
                      font=("Consolas", 9, "bold")).pack(anchor="w")
            variable = tk.StringVar(value=str(value))
            self.overview_stat_vars[key] = variable
            ttk.Label(card, textvariable=variable, foreground=ACCENT,
                      font=("Segoe UI Semibold", 24)).pack(anchor="w", pady=(5, 0))

        ttk.Separator(page).grid(row=5, column=0, columnspan=2, sticky="ew", pady=12)
        ttk.Label(page, text="БЫСТРЫЙ ПЕРЕХОД", foreground=ACCENT,
                  font=("Consolas", 9, "bold")).grid(row=6, column=0, sticky="w", pady=(4, 10))
        actions = ttk.Frame(page)
        actions.grid(row=7, column=0, columnspan=2, sticky="ew")
        for column in range(2):
            actions.columnconfigure(column, weight=1)
        ttk.Button(actions, text="Открыть доктрину KUNGEN",
                   command=lambda: self.open_page("method/okinawan-new-school-shotokan.md")).grid(
                       row=0, column=0, sticky="ew", padx=(0, 8), pady=4)
        ttk.Button(actions, text="Открыть учебную карту",
                   command=lambda: self.open_page("curriculum/learning-map.md")).grid(
                       row=0, column=1, sticky="ew", padx=(8, 0), pady=4)
        ttk.Button(actions, text="Перейти к каталогу техник",
                   command=lambda: self.workspace_tabs.select(self.technique_tab)).grid(
                       row=1, column=0, sticky="ew", padx=(0, 8), pady=4)
        ttk.Button(actions, text="Открыть журнал практики",
                   command=lambda: self.workspace_tabs.select(self.journal_tab)).grid(
                       row=1, column=1, sticky="ew", padx=(8, 0), pady=4)

        safety = ttk.Frame(page, style="Panel.TFrame", padding=16)
        safety.grid(row=8, column=0, columnspan=2, sticky="ew", pady=(18, 0))
        ttk.Label(safety, text="БЕЗОПАСНОСТЬ И СТАТУС МАТЕРИАЛОВ",
                  foreground=ACCENT, font=("Consolas", 9, "bold")).pack(anchor="w")
        ttk.Label(
            safety,
            text=("Каталог техник — авторский рабочий перечень кандидатов, а не утверждённая программа. "
                  "Условия каждой записи обязательны к прочтению. Партнёрская, бросковая и контактная "
                  "практика требует согласия, допуска и непосредственного надзора квалифицированного "
                  "преподавателя. Цифровой журнал не подтверждает ранг или сертификацию."),
            wraplength=920, justify="left",
        ).pack(anchor="w", pady=(7, 0))

        ttk.Label(
            page,
            text="Локальные закладки, история и журнал хранятся на этом устройстве.",
            foreground=MUTED,
        ).grid(row=9, column=0, columnspan=2, sticky="w", pady=(18, 0))

    def _refresh_overview_stats(self) -> None:
        variables = getattr(self, "overview_stat_vars", {})
        values = {
            "pages": len(self.pages),
            "techniques": len(self.technique_catalog),
            "bookmarks": len(self.state.get("bookmarks", [])),
            "journal": len(self.state.get("journal", [])),
        }
        for key, value in values.items():
            if key in variables:
                variables[key].set(str(value))

    def _build_technique_library(self) -> None:
        page = ttk.Frame(self.technique_tab, padding=18)
        page.pack(fill="both", expand=True)
        page.columnconfigure(0, weight=3)
        page.columnconfigure(1, weight=4)
        page.rowconfigure(4, weight=1)

        ttk.Label(page, text="TECHNIQUE REGISTRY", foreground=ACCENT,
                  font=("Consolas", 10, "bold")).grid(row=0, column=0, columnspan=2, sticky="w")
        ttk.Label(
            page,
            text=("Канонический машинный каталог Kungen. Все текущие записи сохраняют "
                  "исходные статусы и ограничения практики."),
            foreground=MUTED, wraplength=900,
        ).grid(row=1, column=0, columnspan=2, sticky="w", pady=(5, 12))

        filters = ttk.Frame(page)
        filters.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(0, 10))
        filters.columnconfigure(0, weight=2)
        filters.columnconfigure(1, weight=1)
        filters.columnconfigure(2, weight=1)
        self.technique_query = tk.StringVar()
        self.technique_category = tk.StringVar(value="Все категории")
        self.technique_practice = tk.StringVar(value="Любые условия")
        search = ttk.Entry(filters, textvariable=self.technique_query)
        search.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        search.bind("<Return>", lambda _event: self._refresh_techniques())
        category_values = ["Все категории"] + sorted({
            CATEGORY_LABELS.get(item["category"], item["category"])
            for item in self.technique_catalog
        })
        practice_values = ["Любые условия"] + sorted({
            PRACTICE_LABELS.get(item["practice"], item["practice"])
            for item in self.technique_catalog
        })
        ttk.Combobox(filters, textvariable=self.technique_category, values=category_values,
                     state="readonly").grid(row=0, column=1, sticky="ew", padx=(0, 8))
        ttk.Combobox(filters, textvariable=self.technique_practice, values=practice_values,
                     state="readonly").grid(row=0, column=2, sticky="ew")
        self.technique_count = tk.StringVar(value=f"{len(self.technique_catalog)} записей")
        ttk.Label(page, textvariable=self.technique_count, foreground=MUTED).grid(
            row=3, column=0, columnspan=2, sticky="w", pady=(0, 6))

        split = ttk.Panedwindow(page, orient="horizontal")
        split.grid(row=4, column=0, columnspan=2, sticky="nsew")
        registry = ttk.Frame(split, style="Panel.TFrame", padding=8)
        detail = ttk.Frame(split, style="Panel.TFrame", padding=14)
        split.add(registry, weight=3)
        split.add(detail, weight=4)

        self.technique_table = ttk.Treeview(
            registry, columns=("category", "practice", "status"), show="tree headings",
            selectmode="browse",
        )
        self.technique_table.heading("#0", text="ТЕХНИКА / ID")
        self.technique_table.heading("category", text="КАТЕГОРИЯ")
        self.technique_table.heading("practice", text="УСЛОВИЕ")
        self.technique_table.heading("status", text="СТАТУС")
        self.technique_table.column("#0", width=245, minwidth=170)
        self.technique_table.column("category", width=140, minwidth=110)
        self.technique_table.column("practice", width=180, minwidth=130)
        self.technique_table.column("status", width=92, anchor="center", stretch=False)
        self.technique_table.pack(fill="both", expand=True)
        self.technique_table.bind("<<TreeviewSelect>>", self._show_technique_selection)
        ttk.Label(detail, text="TECHNIQUE PASSPORT", foreground=ACCENT,
                  font=("Consolas", 9, "bold")).pack(anchor="w")
        self.technique_title = tk.StringVar(value="Выберите запись каталога")
        ttk.Label(detail, textvariable=self.technique_title,
                  font=("Segoe UI Semibold", 17), wraplength=520).pack(anchor="w", pady=(8, 10))
        self.technique_detail = tk.Text(
            detail, wrap="word", height=18, relief="flat", borderwidth=0,
            background=PANEL, foreground=TEXT, padx=14, pady=12,
            font=("Segoe UI", 10),
        )
        detail_scroll = ttk.Scrollbar(detail, orient="vertical", command=self.technique_detail.yview)
        self.technique_detail.configure(yscrollcommand=detail_scroll.set)
        self.technique_detail.pack(side="left", fill="both", expand=True)
        detail_scroll.pack(side="right", fill="y")
        self.technique_detail.configure(state="disabled")
        ttk.Button(
            detail, text="Открыть раздел учебника",
            command=lambda: self.open_page("method/technique-library.md"),
        ).pack(anchor="w", pady=(10, 0))
        self._refresh_techniques()

    def _refresh_techniques(self) -> None:
        if not hasattr(self, "technique_table"):
            return
        query = self.technique_query.get().strip().casefold()
        category = self.technique_category.get()
        practice = self.technique_practice.get()
        for row in self.technique_table.get_children():
            self.technique_table.delete(row)
        count = 0
        for item in self.technique_catalog:
            category_label = CATEGORY_LABELS.get(item["category"], item["category"])
            practice_label = PRACTICE_LABELS.get(item["practice"], item["practice"])
            if category != "Все категории" and category != category_label:
                continue
            if practice != "Любые условия" and practice != practice_label:
                continue
            searchable = " ".join(str(item.get(key) or "") for key in (
                "id", "category", "name_ru", "term", "practice", "status",
                "language_status", "note",
            )).casefold()
            if query and query not in searchable:
                continue
            display_name = item["name_ru"]
            term = item.get("term")
            if term:
                display_name = f"{display_name} · {term}"
            self.technique_table.insert(
                "", "end", iid=item["id"], text=f"{display_name}\n{item['id']}",
                values=(category_label, practice_label, item["status"]),
            )
            count += 1
        self.technique_count.set(f"{count} из {len(self.technique_catalog)} записей · статус каталога сохраняется без изменений")

    def _show_technique_selection(self, _event: object = None) -> None:
        selection = self.technique_table.selection()
        if not selection:
            return
        item = self.techniques_by_id.get(selection[0])
        if item is None:
            return
        self.technique_title.set(item["name_ru"])
        term = item.get("term") or "Не задано; не выводить японское название."
        language = item.get("language_status", "Не указано")
        category = CATEGORY_LABELS.get(item["category"], item["category"])
        practice = PRACTICE_LABELS.get(item["practice"], item["practice"])
        detail = "\n".join((
            f"ID: {item['id']}",
            f"ТЕРМИН: {term}",
            f"КАТЕГОРИЯ: {category} ({item['category']})",
            f"СТАТУС: {item['status']}",
            f"ЯЗЫКОВАЯ ПРОВЕРКА: {language}",
            "",
            "УСЛОВИЯ ПРАКТИКИ",
            practice,
            "",
            "ПРИМЕЧАНИЕ",
            item["note"],
            "",
            "Важно: кандидат каталога не становится утверждённой техникой автоматически. "
            "Сохраняйте указанный допуск и преподавательскую проверку.",
        ))
        self.technique_detail.configure(state="normal")
        self.technique_detail.delete("1.0", "end")
        self.technique_detail.insert("1.0", detail)
        self.technique_detail.configure(state="disabled")

    def _build_journal(self) -> None:
        page = ttk.Frame(self.journal_tab, padding=18)
        page.pack(fill="both", expand=True)
        page.columnconfigure(0, weight=2)
        page.columnconfigure(1, weight=4)
        page.rowconfigure(1, weight=1)

        ttk.Label(page, text="PERSONAL STUDY JOURNAL", foreground=ACCENT,
                  font=("Consolas", 10, "bold")).grid(row=0, column=0, columnspan=2, sticky="w")
        ttk.Label(
            page,
            text=("Локальные заметки о прочитанных материалах и учебных занятиях. "
                  "Записи не являются оценкой квалификации, аттестацией или медицинской рекомендацией."),
            foreground=MUTED, wraplength=900,
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(22, 12))

        form = ttk.Frame(page, style="Panel.TFrame", padding=14)
        form.grid(row=1, column=0, sticky="nsew", padx=(0, 10))
        ttk.Label(form, text="НОВАЯ ЗАПИСЬ", foreground=ACCENT,
                  font=("Consolas", 9, "bold")).pack(anchor="w")
        self.journal_date = tk.StringVar(value=date.today().isoformat())
        self.journal_topic = tk.StringVar()
        self.journal_minutes = tk.StringVar()
        self.journal_technique = tk.StringVar(value="— Без привязки —")
        for caption, variable in (
            ("Дата (ГГГГ-ММ-ДД)", self.journal_date),
            ("Тема / изученный материал", self.journal_topic),
            ("Длительность в минутах (необязательно)", self.journal_minutes),
        ):
            ttk.Label(form, text=caption, foreground=MUTED).pack(anchor="w", pady=(10, 3))
            ttk.Entry(form, textvariable=variable).pack(fill="x")
        ttk.Label(form, text="Связанная техника (необязательно)",
                  foreground=MUTED).pack(anchor="w", pady=(10, 3))
        technique_options = ["— Без привязки —"] + [
            f"{item['id']} · {item['name_ru']}" for item in self.technique_catalog
        ]
        ttk.Combobox(form, textvariable=self.journal_technique, values=technique_options,
                     state="readonly").pack(fill="x")
        ttk.Label(form, text="Заметки / наблюдения", foreground=MUTED).pack(anchor="w", pady=(10, 3))
        self.journal_note = tk.Text(form, height=8, wrap="word", relief="flat",
                                    background=PANEL, foreground=TEXT, padx=9, pady=8)
        self.journal_note.pack(fill="both", expand=True)
        ttk.Button(form, text="Сохранить запись", style="Accent.TButton",
                   command=self._add_journal_entry).pack(fill="x", pady=(12, 0))

        records = ttk.Frame(page, style="Panel.TFrame", padding=12)
        records.grid(row=1, column=1, sticky="nsew", padx=(10, 0))
        records.columnconfigure(0, weight=1)
        records.rowconfigure(1, weight=1)
        self.journal_summary = tk.StringVar(value="0 записей")
        ttk.Label(records, text="ИСТОРИЯ ЗАНЯТИЙ", foreground=ACCENT,
                  font=("Consolas", 9, "bold")).grid(row=0, column=0, sticky="w")
        ttk.Label(records, textvariable=self.journal_summary,
                  foreground=MUTED).grid(row=0, column=1, sticky="e")
        self.journal_table = ttk.Treeview(
            records, columns=("date", "topic", "minutes", "technique"), show="headings",
            selectmode="browse",
        )
        for key, caption in (("date", "ДАТА"), ("topic", "ТЕМА"),
                             ("minutes", "МИН"), ("technique", "ТЕХНИКА")):
            self.journal_table.heading(key, text=caption)
        self.journal_table.column("date", width=105, stretch=False)
        self.journal_table.column("topic", width=250)
        self.journal_table.column("minutes", width=55, anchor="center", stretch=False)
        self.journal_table.column("technique", width=135)
        self.journal_table.grid(row=1, column=0, columnspan=2, sticky="nsew", pady=(8, 8))
        self.journal_table.bind("<<TreeviewSelect>>", self._show_journal_selection)
        self.journal_detail = tk.Text(
            records, height=6, wrap="word", relief="flat", borderwidth=0,
            background=PANEL, foreground=TEXT, padx=10, pady=8,
        )
        self.journal_detail.grid(row=2, column=0, columnspan=2, sticky="ew")
        self.journal_detail.configure(state="disabled")
        actions = ttk.Frame(records)
        actions.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(8, 0))
        ttk.Button(actions, text="Удалить выбранную", command=self._delete_journal_entry).pack(side="left")
        ttk.Button(actions, text="Экспорт CSV…", command=self._export_journal).pack(side="right")

    def _add_journal_entry(self) -> None:
        entry_date = self.journal_date.get().strip()
        topic = self.journal_topic.get().strip()
        duration_text = self.journal_minutes.get().strip()
        if not topic:
            messagebox.showerror("Журнал практики", "Укажите тему занятия или изученный материал.", parent=self)
            return
        try:
            datetime.strptime(entry_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Журнал практики", "Дата должна иметь формат ГГГГ-ММ-ДД.", parent=self)
            return
        minutes: int | None = None
        if duration_text:
            try:
                minutes = int(duration_text)
            except ValueError:
                messagebox.showerror("Журнал практики", "Длительность должна быть целым числом минут.", parent=self)
                return
            if minutes < 1 or minutes > 1440:
                messagebox.showerror("Журнал практики", "Длительность должна быть от 1 до 1440 минут.", parent=self)
                return
        technique_id = self.journal_technique.get().split(" · ", 1)[0]
        if technique_id not in self.techniques_by_id:
            technique_id = ""
        entry = {
            "id": str(uuid4()),
            "date": entry_date,
            "topic": topic,
            "minutes": minutes,
            "technique_id": technique_id,
            "note": self.journal_note.get("1.0", "end").strip(),
            "created_at": datetime.now().isoformat(timespec="seconds"),
        }
        self.state["journal"] = [entry, *self.state.get("journal", [])][:JOURNAL_LIMIT]
        try:
            save_state(self.state)
        except OSError as exc:
            messagebox.showerror("Журнал практики", f"Запись осталась только в текущем сеансе: {exc}", parent=self)
        self.journal_topic.set("")
        self.journal_minutes.set("")
        self.journal_technique.set("— Без привязки —")
        self.journal_note.delete("1.0", "end")
        self._refresh_journal()
        self._refresh_overview_stats()
        if hasattr(self, "journal_table") and self.journal_table.exists(entry["id"]):
            self.journal_table.selection_set(entry["id"])
            self.journal_table.focus(entry["id"])
            self._show_journal_selection()

    def _refresh_journal(self) -> None:
        if not hasattr(self, "journal_table"):
            return
        for row in self.journal_table.get_children():
            self.journal_table.delete(row)
        self.journal_by_id: dict[str, dict[str, Any]] = {}
        records = self.state.get("journal", [])
        for entry in records:
            self.journal_by_id[entry["id"]] = entry
            technique = self.techniques_by_id.get(entry["technique_id"], {})
            self.journal_table.insert(
                "", "end", iid=entry["id"],
                values=(
                    entry["date"], entry["topic"],
                    entry["minutes"] if entry["minutes"] is not None else "—",
                    technique.get("term") or technique.get("name_ru") or "—",
                ),
            )
        self.journal_summary.set(f"{len(records)} из {JOURNAL_LIMIT} записей")
        self._set_journal_detail("Выберите запись, чтобы увидеть заметки.")

    def _show_journal_selection(self, _event: object = None) -> None:
        selection = self.journal_table.selection()
        if not selection:
            return
        entry = getattr(self, "journal_by_id", {}).get(selection[0])
        if entry is None:
            return
        technique = self.techniques_by_id.get(entry["technique_id"], {})
        text = "\n".join((
            f"Дата: {entry['date']}",
            f"Тема: {entry['topic']}",
            f"Длительность: {entry['minutes'] if entry['minutes'] is not None else 'не указана'}",
            f"Техника: {technique.get('name_ru', 'не привязана')} ({entry['technique_id'] or '—'})",
            "",
            entry["note"] or "Заметки отсутствуют.",
        ))
        self._set_journal_detail(text)

    def _set_journal_detail(self, value: str) -> None:
        self.journal_detail.configure(state="normal")
        self.journal_detail.delete("1.0", "end")
        self.journal_detail.insert("1.0", value)
        self.journal_detail.configure(state="disabled")

    def _delete_journal_entry(self) -> None:
        selection = self.journal_table.selection()
        if not selection:
            self.status.set("Выберите запись журнала.")
            return
        if not messagebox.askyesno("Журнал практики", "Удалить выбранную локальную запись?", parent=self):
            return
        selected_id = selection[0]
        self.state["journal"] = [
            entry for entry in self.state.get("journal", []) if entry.get("id") != selected_id
        ]
        try:
            save_state(self.state)
        except OSError as exc:
            messagebox.showerror("Журнал практики", f"Изменение не удалось сохранить: {exc}", parent=self)
        self._refresh_journal()
        self._refresh_overview_stats()

    def _export_journal(self) -> None:
        if not self.state.get("journal"):
            self.status.set("Журнал пуст — экспортировать нечего.")
            return
        selected = filedialog.asksaveasfilename(
            title="Экспорт журнала Kungen",
            defaultextension=".csv",
            filetypes=(("CSV", "*.csv"),),
            initialfile="kungen-study-journal.csv",
            parent=self,
        )
        if not selected:
            return
        try:
            with Path(selected).open("w", encoding="utf-8-sig", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(("date", "topic", "minutes", "technique_id", "note"))
                for entry in self.state["journal"]:
                    writer.writerow((
                        entry["date"], entry["topic"], entry["minutes"] or "",
                        entry["technique_id"], entry["note"],
                    ))
        except OSError as exc:
            messagebox.showerror("Экспорт журнала", str(exc), parent=self)
            return
        self.status.set(f"Экспортировано записей: {len(self.state['journal'])}")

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
        try:
            save_state(self.state)
        except OSError as exc:
            messagebox.showerror("Kungen Learning Studio", f"Local study data could not be saved: {exc}", parent=self)
            return
        self.destroy()


def main() -> int:
    app = KungenReader()
    app.protocol("WM_DELETE_WINDOW", app.on_close)
    app.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
