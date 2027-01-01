from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from tools.platform_paths import user_config_directory, user_data_directory
from tools.practice_journal import default_store_path


class NativeReaderPlatformPathsTests(unittest.TestCase):
    def test_windows_uses_roaming_appdata(self):
        result = user_config_directory(
            system="Windows",
            environ={"APPDATA": r"C:\\Users\\reader\\AppData\\Roaming"},
            home=Path("C:/Users/reader"),
        )
        self.assertEqual(result.name, "Kungen")
        self.assertEqual(result.parent.name, "Roaming")

    def test_windows_falls_back_to_user_profile(self):
        result = user_config_directory(
            system="Windows",
            environ={},
            home=Path("C:/Users/reader"),
        )
        self.assertEqual(
            result,
            Path("C:/Users/reader/AppData/Roaming/Kungen"),
        )

    def test_macos_uses_application_support(self):
        result = user_config_directory(
            system="Darwin",
            environ={},
            home=Path("/Users/reader"),
        )
        self.assertEqual(
            result,
            Path("/Users/reader/Library/Application Support/Kungen"),
        )

    def test_linux_honors_absolute_xdg_config_home(self):
        result = user_config_directory(
            system="Linux",
            environ={"XDG_CONFIG_HOME": "/tmp/reader-config"},
            home=Path("/home/reader"),
        )
        self.assertEqual(result, Path("/tmp/reader-config/kungen"))

    def test_linux_ignores_relative_xdg_config_home(self):
        result = user_config_directory(
            system="Linux",
            environ={"XDG_CONFIG_HOME": "relative/config"},
            home=Path("/home/reader"),
        )
        self.assertEqual(result, Path("/home/reader/.config/kungen"))

    def test_windows_practice_data_uses_local_appdata(self):
        result = user_data_directory(
            system="Windows",
            environ={"LOCALAPPDATA": r"C:\\Users\\reader\\AppData\\Local"},
            home=Path("C:/Users/reader"),
        )
        self.assertEqual(result.name, "Kungen")
        self.assertEqual(result.parent.name, "Local")

    def test_macos_practice_data_uses_application_support(self):
        result = user_data_directory(
            system="Darwin",
            environ={},
            home=Path("/Users/reader"),
        )
        self.assertEqual(
            result,
            Path("/Users/reader/Library/Application Support/Kungen"),
        )

    def test_linux_practice_data_honors_absolute_xdg_data_home(self):
        result = user_data_directory(
            system="Linux",
            environ={"XDG_DATA_HOME": "/tmp/reader-data"},
            home=Path("/home/reader"),
        )
        self.assertEqual(result, Path("/tmp/reader-data/kungen"))

    def test_default_practice_store_uses_platform_data_root(self):
        self.assertEqual(
            default_store_path(),
            user_data_directory() / "practice.jsonl",
        )

    def test_path_resolution_does_not_create_user_data_directories(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory) / "home"
            home.mkdir()
            result = user_config_directory(system="Darwin", home=home, environ={})
            self.assertFalse(result.exists())
            self.assertTrue(home.is_dir())


if __name__ == "__main__":
    unittest.main()
