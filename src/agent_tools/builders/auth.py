from pathlib import Path
import subprocess
from .api import create_project_structure

def create_auth_structure(project_path: str) -> str:
    """Adds JWT authentication. Auto-creates the API if missing."""
    path = Path(project_path).resolve()

    if not path.exists():
        create_project_structure(str(path))

    auth_dir = path / "app" / "auth"
    auth_dir.mkdir(parents=True, exist_ok=True)
    (auth_dir / "__init__.py").write_text("")

    (auth_dir / "routes.py").write_text(
        "from fastapi import APIRouter\n\n"
        "router = APIRouter()\n\n"
        "@router.post('/register')\n"
        "def register():\n"
        "    return {'message': 'Register endpoint'}\n\n"
        "@router.post('/login')\n"
        "def login():\n"
        "    return {'message': 'Login endpoint'}\n"
    )

    # Wire auth router into app/main.py if not already included
    main_file = path / "app" / "main.py"
    if main_file.exists():
        content = main_file.read_text()
        if "app.auth.routes" not in content:
            content = (
                "from app.auth.routes import router as auth_router\n"
                + content
                + '\napp.include_router(auth_router, prefix="/auth", tags=["auth"])\n'
            )
            main_file.write_text(content)

    try:
        subprocess.run(
            ["uv", "add", "passlib[bcrypt]", "python-jose[cryptography]"],
            cwd=path, capture_output=True, text=True, check=True
        )
        return f"Auth structure added to {path}"
    except subprocess.CalledProcessError as e:
        return f"Auth files created, but dependency install failed: {e.stderr}"
