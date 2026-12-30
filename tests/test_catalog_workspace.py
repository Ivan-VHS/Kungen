from __future__ import annotations

import copy
import json
import unittest
from pathlib import Path

from tools.catalog_workspace import (
    CatalogWorkspaceError,
    build_catalog_workspace,
    build_catalog_workspace_from_inputs,
    load_catalog_inputs,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class CatalogWorkspaceTests(unittest.TestCase):
    def test_workspace_links_all_canonical_catalogues(self):
        workspace = build_catalog_workspace(PROJECT_ROOT)
        self.assertEqual(workspace["schema"], "kungen.catalog-workspace.v1")
        self.assertEqual(workspace["counts"]["techniques"], 174)
        self.assertEqual(workspace["counts"]["kata_forms"], 26)
        self.assertEqual(workspace["counts"]["renkei_index"], 100)
        self.assertEqual(workspace["counts"]["low_transition_compositions"], 24)
        self.assertEqual(workspace["counts"]["low_transition_links"], 48)
        self.assertEqual(workspace["counts"]["preparation_drills"], 5)
        self.assertTrue(workspace["guardrails"]["sequence_index_does_not_replace_canonical_markdown"])

    def test_unmapped_codes_and_stances_are_reported_not_guessed(self):
        workspace = build_catalog_workspace(PROJECT_ROOT)
        review = workspace["editorial_review"]
        self.assertIn("KUN-GD", review["unmapped_technique_code_prefixes"])
        self.assertTrue(review["kata_stance_terms_not_in_technique_catalogue"])
        self.assertEqual(review["low_transition_status"], "candidate")

    def test_duplicate_technique_ids_are_rejected(self):
        source = load_catalog_inputs(PROJECT_ROOT)
        source = copy.deepcopy(source)
        source["techniques"]["items"].append(dict(source["techniques"]["items"][0]))
        with self.assertRaisesRegex(CatalogWorkspaceError, "duplicate IDs"):
            build_catalog_workspace_from_inputs(source)

    def test_renkei_index_cannot_become_a_second_sequence_source(self):
        source = load_catalog_inputs(PROJECT_ROOT)
        source["renkei_index"]["generated_from"] = "data/renkei-index.json"
        with self.assertRaisesRegex(CatalogWorkspaceError, "canonical Markdown"):
            build_catalog_workspace_from_inputs(source)

    def test_candidate_movement_records_keep_their_review_boundary(self):
        source = load_catalog_inputs(PROJECT_ROOT)
        self.assertTrue(all(item["status"] == "candidate" for item in source["low_transition"]["items"]))
        self.assertIn("instructor", source["low_transition"]["rule"].lower())


class ComponentIdentityTests(unittest.TestCase):
    def setUp(self):
        self.root = PROJECT_ROOT
        self.passport = json.loads((self.root / ".ecosystem/component.json").read_text(encoding="utf-8"))
        self.adapter = json.loads((self.root / ".ecosystem/adapter.json").read_text(encoding="utf-8"))

    def test_machine_passport_identifies_kungen(self):
        self.assertEqual(self.passport["component_id"], "kungen.handbook-governance")
        self.assertEqual(self.passport["repository"], "Ivan-VHS/Kungen")
        self.assertEqual(self.passport["contract"], "org.ivanvhs.curriculum-unit/1.0")

    def test_handbook_has_no_reaper_runtime_dependency(self):
        self.assertEqual(self.passport["requires"], [])
        self.assertEqual(self.passport["runtime"]["mode"], "documentation_only")

    def test_adapter_remains_pending_without_runtime_claim(self):
        self.assertEqual(self.adapter["runtimeStatus"], "shared-contract-consumer-pending")
        self.assertEqual(self.passport["contract_file"], ".ecosystem/adapter.json")


if __name__ == "__main__":
    unittest.main()
