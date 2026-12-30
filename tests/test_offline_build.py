from __future__ import annotations

import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

import tools.build_offline as build_offline


class OfflineBuildTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.dist = self.root / "dist"
        self.site = self.dist / "offline"
        self.archive = self.dist / "kungen-offline.zip"
        self.dist.mkdir()
        (self.root / "mkdocs.yml").write_text("site_name: test\n", encoding="utf-8")
        self.patches = [
            patch.object(build_offline, "ROOT", self.root),
            patch.object(build_offline, "DIST", self.dist),
            patch.object(build_offline, "OFFLINE_SITE", self.site),
            patch.object(build_offline, "ARCHIVE", self.archive),
            patch.object(build_offline, "STAGING_SITE", self.dist / ".offline-staging"),
            patch.object(build_offline, "STAGING_ARCHIVE", self.dist / ".kungen-offline.zip.tmp"),
            patch.object(build_offline, "BACKUP_SITE", self.dist / ".offline-previous"),
            patch.object(build_offline, "BACKUP_ARCHIVE", self.dist / ".kungen-offline.zip.previous"),
            patch.object(build_offline, "PUBLISH_IN_PROGRESS", self.dist / ".offline-publish-in-progress"),
            patch.object(build_offline, "PUBLISH_COMPLETE", self.dist / ".offline-publish-complete"),
        ]
        for item in self.patches:
            item.start()

    def tearDown(self) -> None:
        for item in reversed(self.patches):
            item.stop()
        self.temp.cleanup()

    def _fake_build(self, command, **kwargs):
        site_dir = Path(command[command.index("--site-dir") + 1])
        site_dir.mkdir(parents=True, exist_ok=True)
        (site_dir / "index.html").write_text("<h1>new handbook</h1>", encoding="utf-8")
        return subprocess.CompletedProcess(command, 0)

    def test_failed_build_preserves_last_known_good_outputs(self) -> None:
        self.site.mkdir()
        (self.site / "index.html").write_text("<h1>previous</h1>", encoding="utf-8")
        with zipfile.ZipFile(self.archive, "w") as output:
            output.writestr("index.html", "<h1>previous</h1>")
        previous_archive = self.archive.read_bytes()

        with patch.object(build_offline.subprocess, "run",
                          side_effect=subprocess.CalledProcessError(1, ["mkdocs"])):
            with self.assertRaises(subprocess.CalledProcessError):
                build_offline.main()

        self.assertEqual((self.site / "index.html").read_text(encoding="utf-8"),
                         "<h1>previous</h1>")
        self.assertEqual(self.archive.read_bytes(), previous_archive)

    def test_interrupted_publish_restores_previous_site_and_archive(self) -> None:
        backup_site = self.dist / ".offline-previous"
        backup_archive = self.dist / ".kungen-offline.zip.previous"
        self.site.mkdir()
        (self.site / "index.html").write_text("<h1>incomplete</h1>", encoding="utf-8")
        backup_site.mkdir()
        (backup_site / "index.html").write_text("<h1>previous</h1>", encoding="utf-8")
        self.archive.write_bytes(b"incomplete archive")
        backup_archive.write_bytes(b"previous archive")
        (self.dist / ".offline-publish-in-progress").write_text(
            '{"site_existed": true, "archive_existed": true}', encoding="utf-8")

        with patch.object(build_offline.subprocess, "run",
                          side_effect=subprocess.CalledProcessError(1, ["mkdocs"])):
            with self.assertRaises(subprocess.CalledProcessError):
                build_offline.main()

        self.assertEqual((self.site / "index.html").read_text(encoding="utf-8"),
                         "<h1>previous</h1>")
        self.assertEqual(self.archive.read_bytes(), b"previous archive")
        self.assertFalse((self.dist / ".offline-publish-in-progress").exists())

    def test_recovery_keeps_old_archive_if_its_backup_move_never_started(self) -> None:
        backup_site = self.dist / ".offline-previous"
        self.site.mkdir()
        (self.site / "index.html").write_text("<h1>incomplete</h1>", encoding="utf-8")
        backup_site.mkdir()
        (backup_site / "index.html").write_text("<h1>previous</h1>", encoding="utf-8")
        self.archive.write_bytes(b"last known good archive")
        (self.dist / ".offline-publish-in-progress").write_text(
            '{"site_existed": true, "archive_existed": true}', encoding="utf-8")

        build_offline.recover_interrupted_publication()

        self.assertEqual((self.site / "index.html").read_text(encoding="utf-8"),
                         "<h1>previous</h1>")
        self.assertEqual(self.archive.read_bytes(), b"last known good archive")

    def test_success_publishes_site_and_archive_from_staging(self) -> None:
        self.site.mkdir()
        (self.site / "index.html").write_text("<h1>previous</h1>", encoding="utf-8")
        with patch.object(build_offline.subprocess, "run", side_effect=self._fake_build):
            self.assertEqual(build_offline.main(), 0)

        self.assertEqual((self.site / "index.html").read_text(encoding="utf-8"),
                         "<h1>new handbook</h1>")
        self.assertTrue(self.archive.is_file())
        with zipfile.ZipFile(self.archive) as result:
            self.assertEqual(result.read("index.html").decode("utf-8"),
                             "<h1>new handbook</h1>")
        self.assertFalse((self.dist / ".offline-staging").exists())


if __name__ == "__main__":
    unittest.main()
