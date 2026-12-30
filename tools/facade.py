"""One command boundary for Kungen's catalogues, practice and repository tools.

The facade keeps each established validator and data model as the authority;
clients select an operation through one callable instead of importing dozens
of small tool entry points.
"""
from __future__ import annotations

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from threading import RLock
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[1]
_OUTPUT_CAPTURE_LOCK = RLock()


class FacadeError(ValueError):
    """Unsupported command or invalid command envelope."""


def execute(command: str, /, **arguments: Any) -> Any:
    """Run one Kungen operation. The command string is the single dispatch key."""
    if not isinstance(command, str) or not command.strip():
        raise FacadeError("command must be a non-empty string")
    root = Path(arguments.get("root", ROOT))

    if command == "catalog.load":
        from tools.catalog_workspace import load_catalog_inputs
        return load_catalog_inputs(root)

    if command == "catalog.build":
        from tools.catalog_workspace import build_catalog_workspace
        return build_catalog_workspace(root)

    if command == "catalog.build_from_inputs":
        from tools.catalog_workspace import build_catalog_workspace_from_inputs
        source = arguments.get("source")
        if not isinstance(source, Mapping):
            raise FacadeError("catalog.build_from_inputs requires a source mapping")
        return build_catalog_workspace_from_inputs(dict(source))

    if command == "practice.default_store":
        from tools.practice_journal import default_store_path
        return default_store_path()

    if command == "practice.append":
        from tools.practice_journal import append_session, default_store_path
        try:
            return append_session(
                arguments.get("store", default_store_path()),
                duration_minutes=arguments["duration_minutes"],
                focus=arguments["focus"],
                notes=arguments.get("notes", ""),
                session_date=arguments.get("session_date"),
                mode=arguments.get("mode", "solo"),
            )
        except KeyError as exc:
            raise FacadeError(f"practice.append missing argument: {exc.args[0]}") from exc

    if command == "practice.load":
        from tools.practice_journal import default_store_path, load_sessions
        return load_sessions(arguments.get("store", default_store_path()))

    if command == "practice.summarize":
        from tools.practice_journal import default_store_path, load_sessions, summarize_sessions
        sessions = arguments.get("sessions")
        if sessions is None:
            sessions = load_sessions(arguments.get("store", default_store_path()))
        if not isinstance(sessions, list):
            raise FacadeError("practice.summarize requires a session list or store path")
        return summarize_sessions(sessions)

    if command == "atlas.load":
        from tools.project_atlas import load_manifest
        return load_manifest()

    if command == "atlas.render":
        from tools.project_atlas import load_manifest, render
        data = arguments.get("data")
        if data is None:
            data = load_manifest()
        if not isinstance(data, dict):
            raise FacadeError("atlas.render requires manifest data")
        return render(data)

    if command.startswith("knowledge."):
        from tools import repository_knowledge as knowledge
        if command == "knowledge.load_contracts":
            return knowledge.load_contracts()
        if command in {"knowledge.verify", "knowledge.show_paths", "knowledge.show_map", "knowledge.search"}:
            output = StringIO()
            error_output = StringIO()
            with _OUTPUT_CAPTURE_LOCK, redirect_stdout(output), redirect_stderr(error_output):
                if command == "knowledge.verify":
                    code = knowledge.verify()
                elif command == "knowledge.show_paths":
                    code = knowledge.show_paths()
                elif command == "knowledge.show_map":
                    code = knowledge.show_map()
                else:
                    query = arguments.get("query")
                    limit = arguments.get("limit", 20)
                    if not isinstance(query, str) or not query.strip():
                        raise FacadeError("knowledge.search requires a non-empty query")
                    if type(limit) is not int or not 1 <= limit <= 200:
                        raise FacadeError("knowledge.search limit must be between 1 and 200")
                    code = knowledge.search(query, limit)
            return {"exit_code": code, "stdout": output.getvalue(), "stderr": error_output.getvalue()}

    validators = {
        "validate.comparative": ("tools.validate_comparative_analysis", "validate"),
        "validate.documentation": ("tools.validate_documentation", "main"),
        "validate.techniques": ("tools.validate_technique_catalogues", "main"),
        "validate.methods": ("tools.validate_method_catalogs", "main"),
        "validate.completeness": ("tools.verify_repository_completeness", "main"),
    }
    if command in validators:
        module_name, callable_name = validators[command]
        module = __import__(module_name, fromlist=[callable_name])
        output = StringIO()
        error_output = StringIO()
        with _OUTPUT_CAPTURE_LOCK, redirect_stdout(output), redirect_stderr(error_output):
            result = getattr(module, callable_name)()
        if command == "validate.comparative":
            errors = result
            return {
                "exit_code": 1 if errors else 0,
                "errors": errors,
                "stdout": output.getvalue(),
                "stderr": error_output.getvalue(),
            }
        return {
            "exit_code": int(result),
            "stdout": output.getvalue(),
            "stderr": error_output.getvalue(),
        }

    raise FacadeError(f"unsupported Kungen command: {command}")
