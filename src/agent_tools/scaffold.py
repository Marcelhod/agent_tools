"""Orchestration: build a project in a staging directory, then move it into place.

This is what "auto-heal" means here: a failure part-way through a multi-step
scaffold leaves no half-written project behind, because nothing is moved to the
target path until every step has succeeded.
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from collections.abc import Callable, Sequence
from pathlib import Path

from .errors import ScaffoldError
from .paths import require_existing_project, require_new_target

Step = tuple[str, Callable[[Path], None]]

# A venv created inside the staging directory contains absolute paths and would
# be broken by the move, so it is discarded and rebuilt at the destination.
_EPHEMERAL = {".venv"}


def scaffold_new(project_path: str, steps: Sequence[Step]) -> str:
    """Run every step in a staging directory, then move the result into place."""
    target = require_new_target(project_path)
    staging = Path(tempfile.mkdtemp(prefix="agent-tools-"))
    build = staging / target.name
    current = "setup"

    try:
        for current, step in steps:
            step(build)
        _drop_ephemeral(build)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(build), str(target))
    except ScaffoldError:
        raise
    except Exception as exc:  # noqa: BLE001 - reported to the agent with context
        raise ScaffoldError(f"'{current}' step failed: {exc}. No files were written to {target}.") from exc
    finally:
        shutil.rmtree(staging, ignore_errors=True)

    _sync_best_effort(target)
    joined = ", ".join(name for name, _ in steps)
    return f"'{target.name}' created at {target} ({joined})."


def scaffold_existing(project_path: str, steps: Sequence[Step]) -> str:
    """Run additive steps inside an existing project.

    These steps only add files, so they run in place. A failure is reported
    explicitly (files may already be written) instead of pretending success.
    """
    target = require_existing_project(project_path)
    current = "setup"

    for current, step in steps:
        try:
            step(target)
        except Exception as exc:  # noqa: BLE001
            raise ScaffoldError(
                f"'{current}' step failed on existing project {target}: {exc}. "
                "Files written before the failure were left in place."
            ) from exc

    joined = ", ".join(name for name, _ in steps)
    return f"Added {joined} to {target}."


def _drop_ephemeral(build: Path) -> None:
    for name in _EPHEMERAL:
        shutil.rmtree(build / name, ignore_errors=True)


def _sync_best_effort(target: Path) -> None:
    """Rebuild the venv at the final path; failure is not fatal."""
    try:
        subprocess.run(
            ["uv", "sync"],
            cwd=target,
            capture_output=True,
            text=True,
            check=True,
        )
    except Exception:  # noqa: BLE001 - the project is valid without a venv
        pass
