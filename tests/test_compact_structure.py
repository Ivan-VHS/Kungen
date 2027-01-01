from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from tools.validate_compact_lists import (
    oversized_list_blocks,
    oversized_table_blocks,
    validate,
    visible_lines,
)


class CompactStructureTests(unittest.TestCase):
    def test_ten_list_items_are_allowed(self) -> None:
        lines = [f"{i}. item" for i in range(1, 11)]
        self.assertEqual(oversized_list_blocks(lines), [])

    def test_eleven_list_items_are_rejected(self) -> None:
        lines = [f"- item {i}" for i in range(11)]
        self.assertEqual(oversized_list_blocks(lines), [(1, 11)])

    def test_fenced_examples_do_not_count(self) -> None:
        fence = "```"
        content = "# Example\n\n" + fence + "md\n" + "\n".join(
            f"- item {i}" for i in range(12)
        ) + "\n" + fence + "\n"
        self.assertEqual(oversized_list_blocks(visible_lines(content)), [])

    def test_table_allows_ten_data_rows(self) -> None:
        lines = ["| A | B |", "|---|---|", *[f"| {i} | x |" for i in range(10)]]
        self.assertEqual(oversized_table_blocks(lines), [])

    def test_table_rejects_eleven_data_rows(self) -> None:
        lines = ["| A | B |", "|---|---|", *[f"| {i} | x |" for i in range(11)]]
        self.assertEqual(oversized_table_blocks(lines), [(1, 11)])

    def test_validate_reports_missing_target(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.assertTrue(validate(root, ("docs/missing.md",)))


if __name__ == "__main__":
    unittest.main()
