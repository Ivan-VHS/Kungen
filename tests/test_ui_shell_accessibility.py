from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SHELL = ROOT / "ui" / "2027" / "index.html"


class KungenShellAccessibilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.source = SHELL.read_text(encoding="utf-8")

    def test_navigation_and_primary_actions_have_real_hit_targets(self) -> None:
        self.assertIn(".nav button { min-height: 44px;", self.source)
        self.assertIn(".btn { min-height: 44px;", self.source)
        self.assertIn(".search { min-height: 44px;", self.source)

    def test_shell_has_keyboard_focus_and_reduced_motion_support(self) -> None:
        self.assertIn("button:focus-visible", self.source)
        self.assertIn("outline: 3px solid var(--accent)", self.source)
        self.assertIn("@media (prefers-reduced-motion: reduce)", self.source)

    def test_compact_shell_reflows_for_mobile_viewports(self) -> None:
        self.assertIn("@media (max-width: 760px)", self.source)
        self.assertIn("grid-template-columns: 58px minmax(0, 1fr)", self.source)
        self.assertIn("height: 100dvh", self.source)


if __name__ == "__main__":
    unittest.main()
