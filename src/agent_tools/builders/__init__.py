"""Scaffolding builders: each one mutates the project directory it is given."""

from .api import create_project_structure
from .auth import create_auth_structure
from .database import create_db_structure
from .docker import create_docker_compose

__all__ = [
    "create_project_structure",
    "create_db_structure",
    "create_auth_structure",
    "create_docker_compose",
]
