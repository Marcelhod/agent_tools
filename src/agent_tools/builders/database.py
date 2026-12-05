"""PostgreSQL layer for an existing project."""

from __future__ import annotations

import subprocess
from pathlib import Path

SESSION_PY = (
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


def create_db_structure(project_path: Path) -> None:
    """Add an SQLAlchemy session module and its dependencies."""
    db_dir = project_path / "app" / "db"
    db_dir.mkdir(parents=True, exist_ok=True)
    (db_dir / "__init__.py").write_text("")
    (db_dir / "session.py").write_text(SESSION_PY)

    subprocess.run(
        ["uv", "add", "sqlalchemy", "psycopg2-binary"],
        cwd=project_path,
        capture_output=True,
        text=True,
        check=True,
    )
