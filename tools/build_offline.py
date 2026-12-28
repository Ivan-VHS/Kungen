#!/usr/bin/env python3
"""Build a self-contained offline Kungen handbook and zip archive."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
OFFLINE_SITE = DIST / "offline"
ARCHIVE = DIST / "kungen-offline.zip"
STAGING_SITE = DIST / ".offline-staging"
STAGING_ARCHIVE = DIST / ".kungen-offline.zip.tmp"
BACKUP_SITE = DIST / ".offline-previous"
BACKUP_ARCHIVE = DIST / ".kungen-offline.zip.previous"
PUBLISH_IN_PROGRESS = DIST / ".offline-publish-in-progress"
PUBLISH_COMPLETE = DIST / ".offline-publish-complete"


def remove_path(path: Path) -> None:
    """Remove a file, directory, or symlink without following symlinks."""
    if path.is_symlink() or path.is_file():
        path.unlink(missing_ok=True)
    elif path.is_dir():
        shutil.rmtree(path)


def recover_interrupted_publication() -> None:
    """Restore the last complete site/archive pair after an interrupted publish."""
    if PUBLISH_COMPLETE.exists():
        remove_path(BACKUP_SITE)
        remove_path(BACKUP_ARCHIVE)
    elif PUBLISH_IN_PROGRESS.exists():
        remove_path(OFFLINE_SITE)
        remove_path(ARCHIVE)
        if BACKUP_SITE.exists() or BACKUP_SITE.is_symlink():
            os.replace(BACKUP_SITE, OFFLINE_SITE)
        if BACKUP_ARCHIVE.exists() or BACKUP_ARCHIVE.is_symlink():
            os.replace(BACKUP_ARCHIVE, ARCHIVE)
    remove_path(PUBLISH_IN_PROGRESS)
    remove_path(PUBLISH_COMPLETE)


def main() -> int:
    if not (ROOT / "mkdocs.yml").is_file():
        print("mkdocs.yml was not found.", file=sys.stderr)
        return 2

    DIST.mkdir(parents=True, exist_ok=True)
    recover_interrupted_publication()
    remove_path(STAGING_SITE)
    remove_path(STAGING_ARCHIVE)

    env = os.environ.copy()
    env["OFFLINE"] = "true"
    command = [
        sys.executable, "-m", "mkdocs", "build",
        "--strict", "--clean", "--site-dir", str(STAGING_SITE),
    ]

    try:
        print("Building offline handbook into a staging directory...")
        subprocess.run(command, cwd=ROOT, env=env, check=True)

        if not (STAGING_SITE / "index.html").is_file():
            print("Build completed without index.html.", file=sys.stderr)
            return 3

        with zipfile.ZipFile(STAGING_ARCHIVE, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for path in sorted(STAGING_SITE.rglob("*")):
                if path.is_file():
                    archive.write(path, path.relative_to(STAGING_SITE))

        # A marker pair makes this two-path publication recoverable after a crash.
        PUBLISH_IN_PROGRESS.write_text("publishing\\n", encoding="utf-8")
        had_site = OFFLINE_SITE.exists() or OFFLINE_SITE.is_symlink()
        had_archive = ARCHIVE.exists() or ARCHIVE.is_symlink()
        if had_site:
            os.replace(OFFLINE_SITE, BACKUP_SITE)
        if had_archive:
            os.replace(ARCHIVE, BACKUP_ARCHIVE)

        try:
            os.replace(STAGING_SITE, OFFLINE_SITE)
            os.replace(STAGING_ARCHIVE, ARCHIVE)
            marker_tmp = PUBLISH_COMPLETE.with_suffix(".tmp")
            marker_tmp.write_text("complete\\n", encoding="utf-8")
            os.replace(marker_tmp, PUBLISH_COMPLETE)
        except Exception:
            remove_path(OFFLINE_SITE)
            remove_path(ARCHIVE)
            if BACKUP_SITE.exists() or BACKUP_SITE.is_symlink():
                os.replace(BACKUP_SITE, OFFLINE_SITE)
            if BACKUP_ARCHIVE.exists() or BACKUP_ARCHIVE.is_symlink():
                os.replace(BACKUP_ARCHIVE, ARCHIVE)
            remove_path(PUBLISH_IN_PROGRESS)
            remove_path(PUBLISH_COMPLETE)
            raise
        else:
            remove_path(BACKUP_SITE)
            remove_path(BACKUP_ARCHIVE)
            remove_path(PUBLISH_IN_PROGRESS)
            remove_path(PUBLISH_COMPLETE)

        print(f"Offline folder: {OFFLINE_SITE}")
        print(f"Offline archive: {ARCHIVE}")
        print("Extract the archive and open index.html.")
        return 0
    finally:
        remove_path(STAGING_SITE)
        remove_path(STAGING_ARCHIVE)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except subprocess.CalledProcessError as error:
        print(f"MkDocs build failed with exit code {error.returncode}.", file=sys.stderr)
        raise SystemExit(error.returncode)
