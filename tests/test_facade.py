from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from tools.facade import FacadeError, execute


class UnifiedFacadeTests(unittest.TestCase):
    def test_single_entry_builds_catalog_workspace(self) -> None:
        workspace = execute("catalog.build")
        self.assertEqual(workspace["schema"], "kungen.catalog-workspace.v1")
        self.assertEqual(workspace["counts"]["renkei_index"], 100)
        self.assertTrue(
            workspace["guardrails"]["candidate_records_are_not_instructor_approved"]
        )

    def test_single_entry_owns_practice_journal_lifecycle(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            store = Path(directory) / "practice.jsonl"
            default_store = execute("practice.default_store")
            self.assertEqual(default_store.name, "practice.jsonl")
            self.assertEqual(default_store.parent.name, "kungen")

            record = execute(
                "practice.append",
                store=store,
                duration_minutes=45,
                focus="kihon",
                notes="Facade regression test",
                session_date="2026-12-28",
                mode="solo",
            )
            self.assertEqual(record["duration_minutes"], 45)
            sessions = execute("practice.load", store=store)
            summary = execute("practice.summarize", sessions=sessions)
            self.assertEqual(len(sessions), 1)
            self.assertEqual(summary["total_minutes"], 45)

    def test_single_entry_renders_project_atlas(self) -> None:
        manifest = execute("atlas.load")
        rendered = execute("atlas.render", data=manifest)
        self.assertIsInstance(rendered, str)
        self.assertIn("<html", rendered.lower())

    def test_single_entry_rejects_unknown_commands_and_bad_inputs(self) -> None:
        with self.assertRaises(FacadeError):
            execute("unknown.operation")
        with self.assertRaises(ValueError):
            execute("practice.append", duration_minutes=0, focus="kihon")


if __name__ == "__main__":
    unittest.main()
