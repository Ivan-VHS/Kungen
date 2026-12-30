from __future__ import annotations

import copy
import unittest
from pathlib import Path

from tools.validate_storm_doctrine import (
    DATA_PATH,
    ROOT,
    read_json,
    validate_payload,
)


class StormDoctrineContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self.payload = read_json(ROOT / DATA_PATH)
        self.schema = read_json(ROOT / "data/schemas/storm-doctrine.v1.schema.json")

    def validate(self, payload=None) -> list[str]:
        return validate_payload(
            copy.deepcopy(payload if payload is not None else self.payload),
            self.schema,
            ROOT,
        )

    def test_canonical_doctrine_passes(self) -> None:
        self.assertEqual(self.validate(), [])

    def test_personification_is_rejected_by_schema(self) -> None:
        payload = copy.deepcopy(self.payload)
        payload["identity"]["personification"] = True
        self.assertTrue(self.validate(payload))

    def test_named_training_roles_are_not_added(self) -> None:
        payload = copy.deepcopy(self.payload)
        payload["anonymization"]["allowed_roles"].append("Storm Master")
        errors = self.validate(payload)
        self.assertTrue(any("allowed_roles" in error for error in errors))

    def test_week_plan_must_be_contiguous(self) -> None:
        payload = copy.deepcopy(self.payload)
        payload["program"][3]["weeks"] = [14, 16]
        errors = self.validate(payload)
        self.assertTrue(any("starts at week" in error for error in errors))

    def test_every_canonical_reference_must_exist(self) -> None:
        payload = copy.deepcopy(self.payload)
        payload["layers"][0]["canonical_refs"][0] = "docs/missing-storm-source.md"
        errors = self.validate(payload)
        self.assertTrue(any("references missing source" in error for error in errors))

    def test_layer_ids_must_be_unique_and_ordered(self) -> None:
        payload = copy.deepcopy(self.payload)
        payload["layers"][1]["id"] = "L00"
        errors = self.validate(payload)
        self.assertTrue(any("canonical L00..L70 order" in error for error in errors))

    def test_high_risk_mode_cannot_be_home_practice(self) -> None:
        payload = copy.deepcopy(self.payload)
        payload["practice_modes"][3]["not_home_practice"] = False
        errors = self.validate(payload)
        self.assertTrue(any("outside home practice" in error for error in errors))

    def test_duplicate_capability_owners_are_rejected(self) -> None:
        payload = copy.deepcopy(self.payload)
        payload["ownership"].append(dict(payload["ownership"][0]))
        errors = self.validate(payload)
        self.assertTrue(any("exactly one ownership record" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
