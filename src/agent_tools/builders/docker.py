"""Docker Compose file for an existing project."""

from __future__ import annotations

from pathlib import Path

COMPOSE = """services:
  db:
    image: postgres:15
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
      POSTGRES_DB: {db_name}
    ports:
      - '5432:5432'
    volumes:
      - postgres_data:/var/lib/postgresql/data

  api:
    build: .
    ports:
      - '8000:8000'
    environment:
      DATABASE_URL: postgresql://postgres:postgres@db:5432/{db_name}
    depends_on:
      - db

volumes:
  postgres_data:
"""


def create_docker_compose(project_path: Path) -> None:
    """Write a compose file wired to the project's database name."""
    db_name = project_path.name.replace("-", "_")
    (project_path / "docker-compose.yml").write_text(COMPOSE.format(db_name=db_name))
