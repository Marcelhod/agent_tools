"""JWT authentication routes for an existing project."""

from __future__ import annotations

import subprocess
from pathlib import Path

ROUTES_PY = (
    "from fastapi import APIRouter\n\n"
    "router = APIRouter()\n\n"
    "@router.post('/register')\n"
    "def register():\n"
    "    return {'message': 'Register endpoint'}\n\n"
    "@router.post('/login')\n"
    "def login():\n"
    "    return {'message': 'Login endpoint'}\n"
)

IMPORT_LINE = "from app.auth.routes import router as auth_router\n"
INCLUDE_LINE = '\napp.include_router(auth_router, prefix="/auth", tags=["auth"])\n'


def create_auth_structure(project_path: Path) -> None:
    """Add auth routes, wire them into the app, and install dependencies."""
    auth_dir = project_path / "app" / "auth"
    auth_dir.mkdir(parents=True, exist_ok=True)
    (auth_dir / "__init__.py").write_text("")
    (auth_dir / "routes.py").write_text(ROUTES_PY)

    main_file = project_path / "app" / "main.py"
    if main_file.exists():
        content = main_file.read_text()
        if "app.auth.routes" not in content:
            main_file.write_text(IMPORT_LINE + content + INCLUDE_LINE)

    subprocess.run(
        ["uv", "add", "passlib[bcrypt]", "python-jose[cryptography]"],
        cwd=project_path,
        capture_output=True,
        text=True,
        check=True,
    )
