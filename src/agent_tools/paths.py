"""Target-path validation.

The tool writes files on behalf of an LLM, so a path that resolves to the
filesystem root, a home directory, or an existing non-empty directory is
refused rather than silently operated on.
"""

from __future__ import annotations

from pathlib import Path

from .errors import ScaffoldError


def require_new_target(project_path: str) -> Path:
    """Resolve a path that must not exist yet (create-style tools)."""
    target = _resolve(project_path)

    if target == Path(target.anchor):
        raise ScaffoldError(f"Refusing to scaffold into the filesystem root: {target}")
    if target == Path.home().resolve():
        raise ScaffoldError(f"Refusing to scaffold into the home directory itself: {target}")
    if target.exists():
        if not target.is_dir():
            raise ScaffoldError(f"Target path is a file, not a directory: {target}")
        if any(target.iterdir()):
            raise ScaffoldError(
                f"Target directory already exists and is not empty: {target}. "
                "Choose a new path, or use an add-on tool (scaffold_database, "
                "scaffold_auth, scaffold_docker) to extend an existing project."
            )
    return target


def require_existing_project(project_path: str) -> Path:
    """Resolve a path that must be an existing uv project (add-on tools)."""
    target = _resolve(project_path)
    if not target.is_dir():
        raise ScaffoldError(f"Project directory does not exist: {target}")
    if not (target / "pyproject.toml").is_file():
        raise ScaffoldError(
            f"{target} is not a Python project (no pyproject.toml). "
            "Run scaffold_api first, or pass the project root."
        )
    return target


def _resolve(project_path: str) -> Path:
    if not project_path or not str(project_path).strip():
        raise ScaffoldError("project_path is required, e.g. 'projects/hr-agent'.")
    return Path(project_path).expanduser().resolve()
