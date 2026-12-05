"""MCP server exposing project-scaffolding tools.

Failures raise ScaffoldError, so the MCP SDK reports the tool call as an error
instead of returning a message that looks like success.
"""

from __future__ import annotations

import functools
from pathlib import Path

from mcp.server import MCPServer

from .builders import (
    create_auth_structure,
    create_db_structure,
    create_docker_compose,
    create_project_structure,
)
from .errors import ScaffoldError
from .scaffold import scaffold_existing, scaffold_new

try:  # the SDK moved these classes between minor releases
    from mcp.server.mcpserver.exceptions import ToolError
except ImportError:  # pragma: no cover
    from mcp.server.mcpserver.server import ToolError

mcp = MCPServer("Agenttools")

API_STEP = ("api", create_project_structure)
DB_STEP = ("database", create_db_structure)
AUTH_STEP = ("auth", create_auth_structure)
DOCKER_STEP = ("docker", create_docker_compose)


def _guard(fn):
    """Turn expected ScaffoldError into a ToolError, so the agent sees the reason.

    The SDK replaces any other exception with "Error executing tool ...", which
    hides why it failed; ToolError is the channel meant for expected failures.
    """

    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        try:
            return fn(*args, **kwargs)
        except ScaffoldError as exc:
            raise ToolError(str(exc)) from exc

    return wrapper


def _api_or_add(project_path: str, step) -> str:
    """Create the project when missing, otherwise add the step in place."""
    target = Path(project_path).expanduser().resolve()
    if target.is_dir() and (target / "pyproject.toml").is_file():
        return scaffold_existing(project_path, [step])
    return scaffold_new(project_path, [API_STEP, step])


@mcp.tool()
@_guard
def scaffold_api(project_path: str) -> str:
    """Create a brand new FastAPI project structure.
    Pass the full target folder path including the project name, e.g., 'projects/hr-agent'."""
    return scaffold_new(project_path, [API_STEP])


@mcp.tool()
@_guard
def scaffold_database(project_path: str) -> str:
    """Adds a PostgreSQL database to a project. Pass the folder path e.g., 'projects/test-app'.
    Creates the FastAPI project first if it does not exist yet."""
    return _api_or_add(project_path, DB_STEP)


@mcp.tool()
@_guard
def scaffold_auth(project_path: str) -> str:
    """Adds JWT auth to a project. Pass the folder path e.g., 'projects/test-app'.
    Creates the FastAPI project first if it does not exist yet."""
    return _api_or_add(project_path, AUTH_STEP)


@mcp.tool()
@_guard
def scaffold_docker(project_path: str) -> str:
    """Adds Docker Compose to a project. Pass the folder path e.g., 'projects/test-app'.
    Creates the FastAPI project first if it does not exist yet."""
    return _api_or_add(project_path, DOCKER_STEP)


@mcp.tool()
@_guard
def scaffold_fullstack(project_path: str) -> str:
    """Create a complete full-stack FastAPI project with PostgreSQL database, JWT auth, and Docker in one step.
    Use this when the user wants a full-stack app or asks for API + database + auth + Docker together.
    All four layers are built in a staging directory first, so a failure leaves nothing behind."""
    return scaffold_new(project_path, [API_STEP, DB_STEP, AUTH_STEP, DOCKER_STEP])


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
