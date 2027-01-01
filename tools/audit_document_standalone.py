
#!/usr/bin/env python3
"""Advisory audit for independently readable KUNGEN Markdown documents."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

DEFAULT_ROOT = Path(__file__).resolve().parents[1]
IGNORED = {".git", ".venv", "site", "build", "dist", "__pycache__", "node_modules"}
CORE = ("title", "summary", "purpose", "scope", "status")
HEADING_TERMS = {
    "purpose": ("purpose", "about", "overview", "reader context", "назначение", "обзор", "контекст"),
    "scope": ("scope", "boundaries", "non-goals", "limitations", "границы", "область", "ограничения", "не входит"),
    "status": ("status", "maturity", "implementation status", "document status", "статус", "готовность", "зрелость"),
    "authority": ("source of truth", "authority", "implementation", "evidence", "исходный код", "источник истины", "реализация", "подтверждение"),
    "verification": ("verification", "tests", "validation", "acceptance", "проверка", "тесты", "валидация", "приёмка"),
    "examples": ("examples", "example", "quick start", "usage", "примеры", "пример", "быстрый старт", "использование", "запуск"),
}


def visible_markdown(content: str) -> tuple[list[str], bool, bool]:
    """Drop fenced code from heading/prose inspection and record useful visual signals."""
    lines: list[str] = []
    fenced = False
    fence_char = ""
    fence_width = 0
    has_code = False
    has_table = False
    tick = chr(96)

    for line in content.splitlines():
        stripped = line.lstrip()
        marker = None
        if stripped.startswith(tick * 3):
            marker = tick
        elif stripped.startswith("~~~"):
            marker = "~"
        if marker is not None:
            if not fenced:
                fenced = True
                fence_char = marker
                fence_width = 3
                has_code = True
            elif marker == fence_char and len(stripped) >= fence_width:
                fenced = False
                fence_char = ""
                fence_width = 0
            continue
        if fenced or stripped.startswith("<!--") or stripped.startswith("-->"):
            continue
        if "|" in line and line.count("|") >= 2:
            has_table = True
        lines.append(line)

    return lines, has_code, has_table


def _headings(lines: list[str]) -> list[str]:
    result = []
    for line in lines:
        match = re.match(r"^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$", line)
        if match:
            result.append(match.group(1).strip().lower())
    return result


def _has_heading(headings: list[str], terms: tuple[str, ...]) -> bool:
    return any(any(term in heading for term in terms) for heading in headings)


def _has_metadata(lines: list[str], terms: tuple[str, ...]) -> bool:
    for line in lines:
        match = re.match(r"^\s*(?:\*\*)?([^:*]{2,80})(?:\*\*)?\s*:\s*\S", line)
        if match and any(term in match.group(1).strip().lower() for term in terms):
            return True
    return False


def _summary(lines: list[str]) -> str:
    seen_title = False
    paragraph: list[str] = []

    def meaningful(value: str) -> bool:
        value = re.sub(r"!?\[[^\]]*\]\([^)]*\)", " ", value)
        value = re.sub(r"<[^>]+>", " ", value)
        value = re.sub(r"[>*_~]", "", value)
        return len(re.sub(r"\s+", " ", value).strip()) >= 40

    for line in lines:
        stripped = line.strip()
        if not stripped:
            if paragraph:
                value = " ".join(paragraph)
                if meaningful(value):
                    return value
                paragraph = []
            continue
        if re.match(r"^#{1,6}\s+", stripped):
            if not seen_title:
                seen_title = True
                continue
            if paragraph:
                value = " ".join(paragraph)
                if meaningful(value):
                    return value
                paragraph = []
            continue
        if not seen_title:
            continue
        if stripped.startswith((">", "-", "*", "|", "<")):
            continue
        if re.match(r"^(?:\*\*)?(?:status|scope|version|reviewed|статус|область|версия)(?:\*\*)?\s*:", stripped, re.I):
            continue
        paragraph.append(stripped)

    if paragraph:
        value = " ".join(paragraph)
        if meaningful(value):
            return value
    return ""


def audit_document(path: str, content: str) -> dict[str, Any]:
    lines, has_code, has_table = visible_markdown(content)
    headings = _headings(lines)
    early = "\n".join(lines[:35]).lower()
    all_text = "\n".join(lines).lower()
    title = any(re.match(r"^\s{0,3}#\s+\S", line) for line in lines)

    signals = {
        "title": title,
        "summary": bool(_summary(lines)),
        "purpose": _has_heading(headings, HEADING_TERMS["purpose"])
            or _has_metadata(lines, HEADING_TERMS["purpose"])
            or "**purpose**" in early or "**назначение**" in early,
        "scope": _has_heading(headings, HEADING_TERMS["scope"])
            or _has_metadata(lines, HEADING_TERMS["scope"])
            or "**scope**" in early or "**область**" in early,
        "status": _has_heading(headings, HEADING_TERMS["status"])
            or _has_metadata(lines, HEADING_TERMS["status"])
            or "**status**" in early or "**статус**" in early or "maturity_status" in early,
        "authority": _has_heading(headings, HEADING_TERMS["authority"])
            or _has_metadata(lines, HEADING_TERMS["authority"])
            or "source of truth" in all_text or "источник истины" in all_text,
        "verification": _has_heading(headings, HEADING_TERMS["verification"])
            or _has_metadata(lines, HEADING_TERMS["verification"]),
        "examples": _has_heading(headings, HEADING_TERMS["examples"]) or has_code,
        "visual": has_table or "mermaid" in all_text,
    }
    missing = [key for key in CORE if not signals[key]]
    recommendations = {
        "title": "Add a descriptive H1 title.",
        "summary": "Add an opening paragraph explaining what the page covers and why it exists.",
        "purpose": "State the reader task or document purpose.",
        "scope": "State included/excluded behavior, supported versions or boundaries.",
        "status": "Identify whether the material is normative, implemented, partial, draft or planned.",
    }
    return {
        "path": path,
        "score": len(CORE) - len(missing),
        "maximum_score": len(CORE),
        "signals": signals,
        "missing": missing,
        "recommendations": [recommendations[key] for key in missing],
    }


def markdown_files(root: Path) -> list[Path]:
    return sorted(
        path for path in root.rglob("*")
        if path.is_file()
        and path.suffix.lower() in {".md", ".mdx"}
        and not any(part in IGNORED for part in path.relative_to(root).parts)
    )


def audit_tree(root: Path) -> dict[str, Any]:
    root = root.resolve()
    if not root.is_dir():
        return {
            "schema": "kungen.documentation-standalone-audit.v1",
            "summary": {
                "documents": 0,
                "unreadable": 1,
                "average_score": 0.0,
                "complete_core_context": 0,
                "needs_editorial_review": 0,
            },
            "documents": [],
            "unreadable": [{"path": ".", "error": f"Audit root is not a directory: {root}"}],
        }
    documents: list[dict[str, Any]] = []
    unreadable: list[dict[str, str]] = []
    for path in markdown_files(root):
        relative = path.relative_to(root).as_posix()
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            unreadable.append({"path": relative, "error": str(exc)})
            continue
        documents.append(audit_document(relative, content))

    scores = [item["score"] for item in documents]
    count = len(documents)
    return {
        "schema": "kungen.documentation-standalone-audit.v1",
        "summary": {
            "documents": count,
            "unreadable": len(unreadable),
            "average_score": round(sum(scores) / count, 2) if count else 0.0,
            "complete_core_context": sum(1 for item in documents if not item["missing"]),
            "needs_editorial_review": sum(1 for item in documents if item["missing"]),
        },
        "documents": documents,
        "unreadable": unreadable,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    parser.add_argument("--json", action="store_true", help="emit the machine-readable report")
    parser.add_argument("--fail-under", type=int, choices=range(0, len(CORE) + 1), default=None)
    args = parser.parse_args(argv)
    report = audit_tree(args.root)

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        summary = report["summary"]
        print(
            "KUNGEN documentation audit: "
            f"{summary['documents']} files; average {summary['average_score']}/{len(CORE)}; "
            f"{summary['complete_core_context']} complete; "
            f"{summary['needs_editorial_review']} for review; "
            f"{summary['unreadable']} unreadable."
        )
        for item in report["documents"]:
            if item["missing"]:
                print(f"{item['path']}: {item['score']}/{len(CORE)} missing {', '.join(item['missing'])}")
        for item in report["unreadable"]:
            print(f"UNREADABLE: {item['path']}: {item['error']}", file=sys.stderr)

    if args.fail_under is not None and any(item["score"] < args.fail_under for item in report["documents"]):
        return 1
    return 1 if report["unreadable"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
