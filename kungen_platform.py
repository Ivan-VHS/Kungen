"""Operating-system conventions for the native Kungen reader."""
from __future__ import annotations

import os
import platform
from collections.abc import Mapping
from pathlib import Path


def user_config_directory(
    *,
    system: str | None = None,
    environ: Mapping[str, str] | None = None,
    home: str | Path | None = None,
) -> Path:
    """Return the native per-user configuration directory without creating it.

    An explicit home/environment makes the resolver deterministic in tests.
    Relative XDG or APPDATA values are ignored rather than being interpreted
    relative to the process working directory.
    """
    operating_system = system or platform.system()
    variables = os.environ if environ is None else environ
    home_path = Path.home() if home is None else Path(home)

    if operating_system == "Windows":
        roaming = variables.get("APPDATA", "")
        if roaming and Path(roaming).is_absolute():
            return Path(roaming) / "Kungen"
        return home_path / "AppData" / "Roaming" / "Kungen"

    if operating_system == "Darwin":
        return home_path / "Library" / "Application Support" / "Kungen"

    xdg_config = variables.get("XDG_CONFIG_HOME", "")
    if xdg_config and Path(xdg_config).is_absolute():
        return Path(xdg_config) / "kungen"
    return home_path / ".config" / "kungen"



def user_data_directory(
    *,
    system: str | None = None,
    environ: Mapping[str, str] | None = None,
    home: str | Path | None = None,
) -> Path:
    """Return the native per-user data directory without creating it."""
    operating_system = system or platform.system()
    variables = os.environ if environ is None else environ
    home_path = Path.home() if home is None else Path(home)

    if operating_system == "Windows":
        local = variables.get("LOCALAPPDATA", "")
        if local:
            return Path(local) / "Kungen"
        return home_path / "AppData" / "Local" / "Kungen"

    if operating_system == "Darwin":
        return home_path / "Library" / "Application Support" / "Kungen"

    xdg_data = variables.get("XDG_DATA_HOME", "")
    if xdg_data and Path(xdg_data).is_absolute():
        return Path(xdg_data) / "kungen"
    return home_path / ".local" / "share" / "kungen"
