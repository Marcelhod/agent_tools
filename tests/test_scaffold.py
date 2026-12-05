from __future__ import annotations

from pathlib import Path

import pytest

from agent_tools import scaffold
from agent_tools.builders import create_db_structure, create_docker_compose
from agent_tools.errors import ScaffoldError
from agent_tools.scaffold import scaffold_existing, scaffold_new
from agent_tools.server import API_STEP, AUTH_STEP, DB_STEP, DOCKER_STEP


def test_scaffold_api_creates_expected_files(tmp_path):
    target = tmp_path / "demo"

    result = scaffold_new(str(target), [API_STEP])

    assert (target / "pyproject.toml").is_file()
    assert (target / "app" / "main.py").is_file()
    assert (target / "app" / "routers" / "__init__.py").is_file()
    assert (target / "Dockerfile").is_file()
    assert (target / ".gitignore").is_file()
    assert "demo" in result


def test_generated_main_compiles(tmp_path):
    target = tmp_path / "compiles"
    scaffold_new(str(target), [API_STEP])

    source = (target / "app" / "main.py").read_text()
    compile(source, "main.py", "exec")  # raises SyntaxError if the template regresses


def test_dockerfile_uses_the_lockfile(tmp_path):
    target = tmp_path / "locked"
    scaffold_new(str(target), [API_STEP])

    dockerfile = (target / "Dockerfile").read_text()
    assert "uv.lock" in dockerfile
    assert "uv sync --frozen" in dockerfile


def test_existing_non_empty_target_is_refused(tmp_path):
    target = tmp_path / "occupied"
    target.mkdir()
    (target / "keep.txt").write_text("user data")

    with pytest.raises(ScaffoldError, match="not empty"):
        scaffold_new(str(target), [API_STEP])

    assert (target / "keep.txt").read_text() == "user data", "user files must be untouched"


def test_failure_mid_build_leaves_nothing_behind(tmp_path, fake_uv):
    target = tmp_path / "doomed"
    fake_uv.fail_on = "sqlalchemy"  # the database step fails after the api step succeeds

    with pytest.raises(ScaffoldError, match="database"):
        scaffold_new(str(target), [API_STEP, DB_STEP])

    assert not target.exists(), "a failed multi-step build must not leave a half-written project"


def test_fullstack_builds_every_layer(tmp_path):
    target = tmp_path / "full"

    scaffold_new(str(target), [API_STEP, DB_STEP, AUTH_STEP, DOCKER_STEP])

    assert (target / "app" / "main.py").is_file()
    assert (target / "app" / "db" / "session.py").is_file()
    assert (target / "app" / "auth" / "routes.py").is_file()
    assert (target / "docker-compose.yml").is_file()
    assert "app.auth.routes" in (target / "app" / "main.py").read_text()


def test_add_database_to_existing_project(tmp_path):
    target = tmp_path / "existing"
    scaffold_new(str(target), [API_STEP])

    result = scaffold_existing(str(target), [DB_STEP])

    assert (target / "app" / "db" / "session.py").is_file()
    assert "database" in result


def test_add_on_tool_refuses_non_project(tmp_path):
    target = tmp_path / "notaproject"
    target.mkdir()

    with pytest.raises(ScaffoldError, match="pyproject.toml"):
        scaffold_existing(str(target), [DB_STEP])


def test_dangerous_paths_are_rejected(tmp_path):
    with pytest.raises(ScaffoldError):
        scaffold_new("/", [API_STEP])
    with pytest.raises(ScaffoldError):
        scaffold_new(str(Path.home()), [API_STEP])
    with pytest.raises(ScaffoldError):
        scaffold_new("", [API_STEP])


def test_docker_compose_matches_project_name(tmp_path):
    target = tmp_path / "my-service"
    scaffold_new(str(target), [API_STEP])
    create_docker_compose(target)

    compose = (target / "docker-compose.yml").read_text()
    assert "POSTGRES_DB: my_service" in compose
    assert "postgresql://postgres:postgres@db:5432/my_service" in compose


def test_db_files_are_written(tmp_path):
    target = tmp_path / "dbonly"
    scaffold_new(str(target), [API_STEP])
    create_db_structure(target)

    session = (target / "app" / "db" / "session.py").read_text()
    assert "DATABASE_URL" in session
    assert "get_db" in session
