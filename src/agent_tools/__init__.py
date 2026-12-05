"""Agent Tools: an MCP server that scaffolds FastAPI projects."""

from .builders import (
    create_auth_structure,
    create_db_structure,
    create_docker_compose,
    create_project_structure,
)
from .errors import ScaffoldError

__all__ = [
    "create_project_structure",
    "create_db_structure",
    "create_auth_structure",
    "create_docker_compose",
    "ScaffoldError",
]
