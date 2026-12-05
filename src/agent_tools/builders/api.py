"""Base FastAPI project scaffold."""

from __future__ import annotations

import subprocess
from pathlib import Path

DOCKERFILE = (
    "FROM python:3.12-slim\n"
    "WORKDIR /app\n"
    "COPY pyproject.toml uv.lock ./\n"
    "RUN pip install --no-cache-dir uv && uv sync --frozen --no-dev\n"
    "COPY . .\n"
    'CMD ["uv", "run", "--no-dev", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]\n'
)


def create_project_structure(build: Path) -> None:
    """Create a FastAPI project inside `build` (which must not exist yet)."""
    project_name = build.name
    build.mkdir(parents=True, exist_ok=False)

    subprocess.run(
        ["uv", "init", "--no-package", "--no-workspace", str(build)],
        capture_output=True,
        text=True,
        check=True,
    )
    (build / "main.py").unlink(missing_ok=True)

    app_dir = build / "app"
    app_dir.mkdir()
    (app_dir / "__init__.py").write_text("")
    (app_dir / "main.py").write_text(
        "from fastapi import FastAPI\n\n"
        f'app = FastAPI(title="{project_name}")\n\n'
        '@app.get("/")\n'
        "def read_root():\n"
        f'    return {{"message": "Hello from {project_name}"}}\n'
    )

    routers_dir = app_dir / "routers"
    routers_dir.mkdir()
    (routers_dir / "__init__.py").write_text("")

    subprocess.run(
        ["uv", "add", "fastapi", "uvicorn[standard]"],
        cwd=build,
        capture_output=True,
        text=True,
        check=True,
    )
    subprocess.run(
        ["uv", "lock"], cwd=build, capture_output=True, text=True, check=True
    )

    (build / "Dockerfile").write_text(DOCKERFILE)
    (build / ".gitignore").write_text("__pycache__/\n*.pyc\n.venv/\n.env\ndata/\n")
