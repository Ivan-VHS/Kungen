# Native reader platform compatibility

The Kungen reader uses the system Python Tkinter host and reads the canonical Markdown corpus. User state is stored separately from the repository and uses each operating system's normal per-user configuration location:

- Windows: `%APPDATA%\\Kungen` (fallback: `%USERPROFILE%\\AppData\\Roaming\\Kungen`).
- macOS: `~/Library/Application Support/Kungen`.
- Linux and other Unix-like hosts: `$XDG_CONFIG_HOME/kungen` when the XDG path is absolute; otherwise `~/.config/kungen`.

The path resolver does not create directories until the reader writes state. Relative environment overrides are ignored so state never becomes dependent on the current working directory.

The native-reader portability workflow tests path resolution on Windows, macOS and Linux. The handbook build workflow remains responsible for validating the online and offline documentation outputs. Linux installations need the distribution's Tk runtime package when the selected Python build does not bundle Tkinter.
