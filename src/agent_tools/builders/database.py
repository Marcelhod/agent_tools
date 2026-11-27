import subprocess
from pathlib import Path
from .api import create_project_structure

def create_db_structure(project_path: str) -> str:
    """Adds a PostgreSQL database structure. Auto-creates the API if missing."""
    path = Path(project_path).resolve()

    if not path.exists():
        create_project_structure(str(path))

    db_dir = path / "app" / "db"
    db_dir.mkdir(parents=True, exist_ok=True)
    (db_dir / "__init__.py").write_text("")

    (db_dir / "session.py").write_text(
        "import os\n"
        "from sqlalchemy import create_engine\n"
        "from sqlalchemy.orm import sessionmaker, declarative_base\n\n"
        "SQLALCHEMY_DATABASE_URL = os.getenv(\n"
        '    "DATABASE_URL",\n'
        '    "postgresql://postgres:postgres@db:5432/app_db",\n'
        ")\n\n"
        "engine = create_engine(SQLALCHEMY_DATABASE_URL)\n"
        "SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)\n"
        "Base = declarative_base()\n\n"
        "def get_db():\n"
        "    db = SessionLocal()\n"
        "    try:\n"
        "        yield db\n"
        "    finally:\n"
        "        db.close()\n"
    )

    try:
        subprocess.run(
            ["uv", "add", "sqlalchemy", "psycopg2-binary"],
            cwd=path, capture_output=True, text=True, check=True
        )
        return f"Database structure added to {path}"
    except subprocess.CalledProcessError as e:
        return f"Database files created, but dependency install failed: {e.stderr}"
