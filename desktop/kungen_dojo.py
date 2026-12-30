"""Kungen Dojo Desk — native offline study and practice notebook."""
from __future__ import annotations

import json
import os
import tkinter as tk
from datetime import datetime
from pathlib import Path
from tkinter import messagebox, ttk

ROOT = Path(__file__).resolve().parents[1]

def data_path() -> Path:
    if os.name == "nt":
        base = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
    else:
        base = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))
    return base / "Ivan-VHS" / "Kungen" / "session-notes.json"

class KungenDojo(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Kungen / Dojo Desk")
        self.geometry("1320x820")
        self.minsize(1000, 650)
        self.configure(bg="#E3D8C4")
        self.documents: dict[str, Path] = {}
        self._build()
        self._load_documents()
        self._load_notes()

    def _build(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(".", font=("Segoe UI", 10), background="#F5EEDF", foreground="#211C1A")
        style.configure("TFrame", background="#F5EEDF")
        style.configure("Ink.TFrame", background="#211C1A")
        style.configure("Panel.TFrame", background="#FBF7ED", relief="solid", borderwidth=1)
        style.configure("Glass.TFrame", background="#FFFDF7", relief="solid", borderwidth=1)
        style.configure("Inset.TFrame", background="#EFE4D0", relief="sunken", borderwidth=1)
        style.configure("TLabel", background="#F5EEDF", foreground="#211C1A")
        style.configure("Muted.TLabel", foreground="#796D61")
        style.configure("Eyebrow.TLabel", background="#FBF7ED", foreground="#8A4B34",
                        font=("Segoe UI", 8, "bold"))
        style.configure("ReaderTitle.TLabel", background="#FBF7ED", foreground="#332722",
                        font=("Georgia", 18, "bold"))
        style.configure("Status.TLabel", background="#211C1A", foreground="#E8D7B9",
                        font=("Consolas", 9))
        style.configure("Hero.TLabel", background="#211C1A", foreground="#FBF4E7", font=("Georgia", 25))
        style.configure("Section.TLabel", background="#FBF7ED", foreground="#332722", font=("Georgia", 15, "bold"))
        style.configure("TButton", background="#E2D5BE", foreground="#2B211C",
                        padding=(14, 10), bordercolor="#BFAF96", focusthickness=2,
                        focuscolor="#9D3A31")
        style.map("TButton", background=[("active", "#D4C3A8"), ("pressed", "#C5B18F")],
                  bordercolor=[("focus", "#9D3A31")])
        style.configure("Seal.TButton", background="#9D3A31", foreground="#FFF7E9", padding=(14, 9), font=("Segoe UI Semibold", 10))
        style.map("Seal.TButton", background=[("active", "#B64A3F"), ("pressed", "#7C2A24")])
        style.configure("Treeview", background="#FBF7ED", fieldbackground="#FBF7ED",
                        foreground="#2D2520", rowheight=36, borderwidth=0,
                        font=("Segoe UI", 10))
        style.configure("Treeview.Heading", background="#E5D8C3", foreground="#4F4035",
                        padding=(10, 9), relief="flat", font=("Segoe UI Semibold", 9))
        style.map("Treeview", background=[("selected", "#DED2BD")], foreground=[("selected", "#241B17")])

        shell = ttk.Frame(self, padding=18)
        shell.pack(fill="both", expand=True)
        masthead = ttk.Frame(shell, style="Ink.TFrame", padding=(18, 15))
        masthead.pack(fill="x", pady=(0, 14))
        ttk.Label(masthead, text="KUNGEN", style="Hero.TLabel").pack(side="left")
        ttk.Label(masthead, text="道  /  DOJO DESK     ·     OFFLINE HANDBOOK & PRACTICE JOURNAL",
                  background="#211C1A", foreground="#D7C4A7").pack(side="left", padx=22, pady=(12, 0))
        ttk.Label(masthead, text="SHU · GI · TAI", background="#211C1A", foreground="#D9A18D").pack(side="right", pady=(12, 0))

        work = ttk.Frame(shell)
        work.pack(fill="both", expand=True)
        library = ttk.Frame(work, style="Panel.TFrame", padding=12)
        library.pack(side="left", fill="y")
        library.configure(width=300)
        library.pack_propagate(False)
        ttk.Label(library, text="STUDY INDEX", style="Section.TLabel").pack(anchor="w", pady=(3, 8))
        ttk.Label(library, text="Choose a handbook entry", style="Muted.TLabel").pack(anchor="w", pady=(0, 10))
        self.tree = ttk.Treeview(library, show="tree", selectmode="browse")
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self._open_document)

        centre = ttk.Frame(work, style="Panel.TFrame", padding=18)
        centre.pack(side="left", fill="both", expand=True, padx=12)
        self.heading = ttk.Label(centre, text="The Kungen handbook", style="Section.TLabel")
        self.heading.pack(anchor="w")
        self.path_label = ttk.Label(centre, text="Select an entry from the study index.", style="Muted.TLabel")
        self.path_label.pack(anchor="w", pady=(4, 12))
        self.reader = tk.Text(centre, wrap="word", bg="#F4ECDD", fg="#302720", insertbackground="#9D3A31",
                              relief="flat", padx=18, pady=16, font=("Georgia", 11), spacing1=2, spacing3=4)
        self.reader.pack(fill="both", expand=True)
        self.reader.insert("1.0", "Kungen is an offline learning library for karate study.\n\nUse the index to open curriculum, kata, kihon, bunkai, movement and safeguarding references. This reader does not certify lineage or replace qualified in-person instruction.")
        self.reader.configure(state="disabled")

        journal = ttk.Frame(work, style="Panel.TFrame", padding=14)
        journal.pack(side="left", fill="y")
        journal.configure(width=270)
        journal.pack_propagate(False)
        ttk.Label(journal, text="PRACTICE JOURNAL", style="Section.TLabel").pack(anchor="w")
        ttk.Label(journal, text="Personal study notes · stored locally", style="Muted.TLabel", wraplength=225).pack(anchor="w", pady=(5, 12))
        ttk.Label(journal, text="Focus").pack(anchor="w")
        self.focus = ttk.Entry(journal)
        self.focus.pack(fill="x", pady=(4, 10))
        ttk.Label(journal, text="Minutes").pack(anchor="w")
        self.minutes = ttk.Spinbox(journal, from_=1, to=300, width=8)
        self.minutes.set("20")
        self.minutes.pack(anchor="w", pady=(4, 10))
        ttk.Label(journal, text="Reflection").pack(anchor="w")
        self.note = tk.Text(journal, height=15, wrap="word", bg="#EFE4D0", fg="#302720", insertbackground="#9D3A31", relief="flat", padx=10, pady=10)
        self.note.pack(fill="both", expand=True, pady=(4, 10))
        ttk.Button(journal, text="Save study entry", style="Seal.TButton", command=self._save_note).pack(fill="x")
        ttk.Label(journal, text="Practice at an appropriate level and under suitable supervision.",
                  style="Muted.TLabel", wraplength=225).pack(anchor="w", pady=(12, 0))

    def _load_documents(self) -> None:
        folders = ("docs/curriculum", "docs/technique", "docs/techniques", "docs/method", "docs/safety")
        for folder_name in folders:
            folder = ROOT / folder_name
            if not folder.exists():
                continue
            parent = self.tree.insert("", "end", text=folder_name.split("/")[-1].replace("-", " ").title(), open=True)
            for path in sorted(folder.glob("*.md")):
                item = self.tree.insert(parent, "end", text=path.stem.replace("-", " ").title())
                self.documents[item] = path
        if not self.documents:
            self.tree.insert("", "end", text="No local handbook entries found")

    def _open_document(self, _event=None) -> None:
        selected = self.tree.selection()
        if not selected or selected[0] not in self.documents:
            return
        path = self.documents[selected[0]]
        try:
            content = path.read_text(encoding="utf-8")
        except OSError as error:
            messagebox.showerror("Could not read entry", str(error), parent=self)
            return
        self.heading.configure(text=path.stem.replace("-", " ").title())
        self.path_label.configure(text=path.relative_to(ROOT).as_posix())
        self.reader.configure(state="normal")
        self.reader.delete("1.0", "end")
        self.reader.insert("1.0", content)
        self.reader.configure(state="disabled")

    def _load_notes(self) -> None:
        try:
            data = json.loads(data_path().read_text(encoding="utf-8"))
            if isinstance(data, dict):
                self.focus.insert(0, str(data.get("focus", "")))
                self.note.insert("1.0", str(data.get("reflection", "")))
                self.minutes.set(str(data.get("minutes", 20)))
        except (OSError, ValueError, TypeError):
            pass

    def _save_note(self) -> None:
        try:
            minutes = max(1, min(300, int(self.minutes.get())))
        except ValueError:
            messagebox.showwarning("Check duration", "Enter a number of minutes from 1 to 300.", parent=self)
            return
        path = data_path()
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            payload = {"saved_at": datetime.now().astimezone().isoformat(timespec="seconds"),
                       "focus": self.focus.get().strip(), "minutes": minutes,
                       "reflection": self.note.get("1.0", "end-1c")}
            path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        except OSError as error:
            messagebox.showerror("Could not save entry", str(error), parent=self)
            return
        messagebox.showinfo("Journal saved", "Your study entry was saved locally.", parent=self)

if __name__ == "__main__":
    KungenDojo().mainloop()
