from __future__ import annotations

import unittest

from tools.validate_documentation import safe_relative_path


class DocumentationPathTests(unittest.TestCase):
    def test_accepts_canonical_repository_paths(self) -> None:
        self.assertEqual(safe_relative_path("docs/index.md"), "docs/index.md")
        self.assertEqual(safe_relative_path(".github/workflows/ci.yml"), ".github/workflows/ci.yml")

    def test_rejects_noncanonical_or_cross_platform_paths(self) -> None:
        for value in (
            "",
            " docs/index.md ",
            "../outside.md",
            "./docs/index.md",
            "docs//index.md",
            "/etc/passwd",
            "C:/Windows/system.ini",
            "docs\\\\index.md",
            "docs/CON.txt",
            "docs/name.",
            "docs/bad?.md",
        ):
            with self.subTest(path=value):
                with self.assertRaises(ValueError):
                    safe_relative_path(value)


if __name__ == "__main__":
    unittest.main()
