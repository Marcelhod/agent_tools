from mcp.server import MCPServer
from .builders import (
    create_db_structure,
    create_auth_structure,
    create_docker_compose,
    create_project_structure
)

mcp = MCPServer("Agenttools")

@mcp.tool()
def scaffold_api(project_path: str) -> str:
    """Create a brand new FastAPI project structure.
    Pass the full target folder path including the project name, e.g., 'projects/hr-agent'."""
    return create_project_structure(project_path)

@mcp.tool()
def scaffold_database(project_path: str) -> str:
    """Adds a database to a project. Pass the folder path e.g., 'projects/test-app'."""
    return create_db_structure(project_path)

@mcp.tool()
def scaffold_auth(project_path: str) -> str:
    """Adds JWT auth to a project. Pass the folder path e.g., 'projects/test-app'."""
    return create_auth_structure(project_path)

@mcp.tool()
def scaffold_docker(project_path: str) -> str:
    """Adds Docker to a project. Pass the folder path e.g., 'projects/test-app'."""
    return create_docker_compose(project_path)

@mcp.tool()
def scaffold_fullstack(project_path: str) -> str:
    """Create a complete full-stack FastAPI project with PostgreSQL database, JWT auth, and Docker in one step.
    Use this when the user wants a full-stack app or asks for API + database + auth + Docker together.
    Pass the full path e.g., 'projects/hr-agent'."""
    steps = [
        ("API", create_project_structure),
        ("Database", create_db_structure),
        ("Auth", create_auth_structure),
        ("Docker", create_docker_compose),
    ]
    
    results = []
    for name, builder in steps:
        output = builder(project_path)
        results.append(f"[{name}] {output}")
        if output.startswith(("Error:", "Failed", "Unexpected error")):
            return "Full-stack scaffolding halted:\n" + "\n".join(results)
            
    return "Full-stack project scaffolded successfully:\n" + "\n".join(results)


def main():
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()
