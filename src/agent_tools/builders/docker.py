from pathlib import Path
from .api import create_project_structure

def create_docker_compose(project_path: str) -> str:
    """Adds Docker Compose. Auto-creates the API if missing."""
    path = Path(project_path).resolve()

    if not path.exists():
        create_project_structure(str(path))

    db_name = path.name.replace("-", "_")
    (path / "docker-compose.yml").write_text(
        "services:\n"
        "  db:\n"
        "    image: postgres:15\n"
        "    environment:\n"
        "      POSTGRES_USER: postgres\n"
        "      POSTGRES_PASSWORD: postgres\n"
        f"      POSTGRES_DB: {db_name}\n"
        "    ports:\n"
        "      - '5432:5432'\n"
        "    volumes:\n"
        "      - postgres_data:/var/lib/postgresql/data\n\n"
        "  api:\n"
        "    build: .\n"
        "    ports:\n"
        "      - '8000:8000'\n"
        "    environment:\n"
        f"      DATABASE_URL: postgresql://postgres:postgres@db:5432/{db_name}\n"
        "    depends_on:\n"
        "      - db\n\n"
        "volumes:\n"
        "  postgres_data:\n"
    )
    return f"Docker Compose file created at {path}"
