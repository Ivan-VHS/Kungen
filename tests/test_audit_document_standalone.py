
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from tools.audit_document_standalone import audit_document, audit_tree


class StandaloneDocumentAuditTests(unittest.TestCase):
    def test_complete_reference_page_has_full_core_score(self) -> None:
        source = """# Example API Contract

This page specifies the bounded input and output behavior of the Example API for application developers.

## Purpose
Explain how a caller should use the interface.

## Scope
Only version 1 is covered; network transport is excluded.

## Status
Implemented and verified on the listed host profile.

## Source of truth
See the implementation and schema.

## Verification
Run the focused tests.

| Field | Type |
|---|---|
| count | integer |

COMMAND = chr(96) * 3
"""
        source = source.replace("COMMAND = chr(96) * 3", chr(96) * 3 + "sh\nexample --check\n" + chr(96) * 3)
        report = audit_document("docs/example.md", source)
        self.assertEqual(report["score"], 5)
        self.assertEqual(report["missing"], [])
        self.assertTrue(report["signals"]["authority"])
        self.assertTrue(report["signals"]["visual"])
        self.assertTrue(report["signals"]["examples"])

    def test_sparse_note_reports_missing_context_without_rewriting(self) -> None:
        source = "# Short note\n\nA short technical note with no scope or status metadata.\n"
        report = audit_document("docs/note.md", source)
        self.assertEqual(report["score"], 2)
        self.assertIn("purpose", report["missing"])
        self.assertIn("scope", report["missing"])
        self.assertIn("status", report["missing"])
        self.assertIn("summary", report["missing"])

    def test_fenced_code_does_not_create_false_headings(self) -> None:
        tick = chr(96) * 3
        source = "# Parser reference\n\nA self-contained reference page explaining the valid parser input forms and output contract.\n\n" + tick + "text\n## Scope\n## Status\n" + tick + "\n"
        report = audit_document("docs/parser.md", source)
        self.assertFalse(report["signals"]["scope"])
        self.assertFalse(report["signals"]["status"])


    def test_missing_audit_root_is_reported_as_unreadable(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            missing = Path(directory) / "not-a-repository"
            report = audit_tree(missing)
            self.assertEqual(report["summary"]["documents"], 0)
            self.assertEqual(report["summary"]["unreadable"], 1)
            self.assertEqual(report["unreadable"][0]["path"], ".")
            self.assertIn("not a directory", report["unreadable"][0]["error"])

    def test_tree_report_is_deterministic_and_ignores_build_folders(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "site").mkdir()
            (root / "docs" / "b.md").write_text("# B\n\nA document explaining B in sufficient context for a reader.\n", encoding="utf-8")
            (root / "docs" / "a.md").write_text("# A\n\nA document explaining A in sufficient context for a reader.\n", encoding="utf-8")
            (root / "site" / "generated.md").write_text("# Generated\n", encoding="utf-8")

            first = audit_tree(root)
            second = audit_tree(root)
            self.assertEqual(first, second)
            self.assertEqual([item["path"] for item in first["documents"]], ["docs/a.md", "docs/b.md"])
            self.assertEqual(first["summary"]["documents"], 2)


if __name__ == "__main__":
    unittest.main()
