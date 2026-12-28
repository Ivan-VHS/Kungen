from __future__ import annotations

import tempfile
from pathlib import Path

from tools.facade import FacadeError, execute


def test_single_entry_builds_catalog_workspace() -> None:
    workspace = execute("catalog.build")
    assert workspace["schema"] == "kungen.catalog-workspace.v1"
    assert workspace["counts"]["renkei_index"] == 100
    assert workspace["guardrails"]["candidate_records_are_not_instructor_approved"] is True


def test_single_entry_owns_practice_journal_lifecycle() -> None:
    with tempfile.TemporaryDirectory() as directory:
        store = Path(directory) / "practice.jsonl"
        default_store = execute("practice.default_store")
        assert default_store.name == "practice.jsonl"
        assert default_store.parent.name == "kungen"
        record = execute(
            "practice.append",
            store=store,
            duration_minutes=45,
            focus="kihon",
            notes="Facade regression test",
            session_date="2026-12-28",
            mode="solo",
        )
        assert record["duration_minutes"] == 45
        sessions = execute("practice.load", store=store)
        summary = execute("practice.summarize", sessions=sessions)
        assert len(sessions) == 1
        assert summary["total_minutes"] == 45


def test_single_entry_renders_project_atlas() -> None:
    manifest = execute("atlas.load")
    rendered = execute("atlas.render", data=manifest)
    assert isinstance(rendered, str)
    assert "<html" in rendered.lower()


def test_single_entry_rejects_unknown_commands_and_bad_inputs() -> None:
    try:
        execute("unknown.operation")
    except FacadeError:
        pass
    else:
        raise AssertionError("unknown commands must fail closed")

    try:
        execute("practice.append", duration_minutes=0, focus="kihon")
    except ValueError:
        pass
    else:
        raise AssertionError("invalid practice record must be rejected")
