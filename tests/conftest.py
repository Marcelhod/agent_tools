"""Tests run offline: `uv` is never invoked, and nothing is written outside tmp_path."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agent_tools import scaffold  # noqa: E402


class FakeUv:
    """Stands in for `uv init/add/lock/sync`, recording the commands it saw."""

    def __init__(self) -> None:
        self.calls: list[list[str]] = []
        self.fail_on: str | None = None

    def __call__(self, cmd, *args, **kwargs):  # noqa: ANN001, ANN002, ANN003
        self.calls.append(list(cmd))
        if self.fail_on and self.fail_on in " ".join(cmd):
            raise subprocess.CalledProcessError(1, cmd, output="", stderr="simulated uv failure")
        if len(cmd) > 1 and cmd[1] == "init":
            # A real `uv init` creates the directory and a pyproject.toml.
            target = Path(cmd[-1])
            target.mkdir(parents=True, exist_ok=True)
            (target / "pyproject.toml").write_text("[project]\nname = \"scaffolded\"\nversion = \"0.1.0\"\n")
        return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")


@pytest.fixture(autouse=True)
def fake_uv(monkeypatch):
    fake = FakeUv()
    monkeypatch.setattr(subprocess, "run", fake)
    return fake
