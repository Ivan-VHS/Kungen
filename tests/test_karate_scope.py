from __future__ import annotations

import unittest

from tools.validate_karate_scope import validate_scope_text


class KarateScopeRulesTests(unittest.TestCase):
    def test_active_core_rejects_retired_modules(self) -> None:
        violations = validate_scope_text(
            "docs/method/core-methodology.md",
            "Motaseta is still an active branch.",
        )
        self.assertTrue(violations)

    def test_active_core_rejects_external_style_names(self) -> None:
        violations = validate_scope_text(
            "docs/method/technique-library.md",
            "Boxing combinations are a donor for the active technique library.",
        )
        self.assertTrue(violations)

    def test_archive_can_retain_comparative_names(self) -> None:
        violations = validate_scope_text(
            "docs/research/comparative-martial-arts-150.md",
            "Historical comparison of Boxing, Judo and Muay Thai.",
        )
        self.assertEqual([], violations)

    def test_karate_only_language_is_allowed(self) -> None:
        violations = validate_scope_text(
            "docs/method/karate-movement-and-maai.md",
            "Kihon, Kata, Bunkai, Renkei, Maai, Taisabaki and Kumite.",
        )
        self.assertEqual([], violations)


if __name__ == "__main__":
    unittest.main()
