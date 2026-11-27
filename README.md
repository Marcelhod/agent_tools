# Agent Tools (MCP Server)

An MCP (Model Context Protocol) server that empowers AI assistants like **Continue**, **Cursor**, and **Claude Desktop** to autonomously scaffold production-ready **FastAPI** applications with **PostgreSQL**, **JWT authentication**, and **Docker**.

---

## 🚀 Available Tools

| Tool | Description |
| :--- | :--- |
| **`scaffold_fullstack`** | Scaffolds the complete stack (**API** + **PostgreSQL** + **JWT Auth** + **Docker**) in a single command. |
| **`scaffold_api`** | Initializes a `uv`-managed FastAPI project structure with `Dockerfile` and `.gitignore`. |
| **`scaffold_database`** | Injects a PostgreSQL database layer using SQLAlchemy (`app/db/session.py`) with auto-heal support. |
| **`scaffold_auth`** | Configures JWT authentication routes (`app/auth/routes.py` with `/register` and `/login`). |
| **`scaffold_docker`** | Generates a `docker-compose.yml` file to orchestrate the FastAPI service and PostgreSQL database. |

---

## 📋 Prerequisites

* **Python** `>= 3.10`
* **[uv](https://astral.sh)** for execution and project management
* An **MCP-compatible client** (Continue, Cursor, or Claude Desktop)

---

## 🛠️ Installation & Configuration

Run the server directly via `uvx` without cloning the repository:

### Continue (VS Code) — `config.yaml`
```yaml
mcpServers:
  - name: Agent tools
    command: uvx
    args:
      - "--from"
      - "git+https://github.com/Marcelhod/agent_tools.git"
      - "agent-tools"
```

### Cursor / Claude Desktop — `mcp.json`
```json
{
  "mcpServers": {
    "agent-tools": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/Marcelhod/agent_tools.git",
        "agent-tools"
      ]
    }
  }
}
```

---

## 💡 Example Prompts

* **Full-stack in one shot:**
  > *"Create a full-stack FastAPI application at `projects/hr-agent` with a PostgreSQL database, JWT authentication, and Docker."*
* **Step-by-step:**
  > *"Create a new FastAPI backend at `projects/hr-agent`, then add a PostgreSQL database and Docker setup."*

---

## 📂 Generated Project Structure

```text
projects/hr-agent/
├── app/
│   ├── auth/
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── db/
│   │   ├── __init__.py
│   │   └── session.py
│   ├── routers/
│   │   └── __init__.py
│   ├── __init__.py
│   └── main.py
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── pyproject.toml
└── uv.lock
```

---

## 🔧 Local Development & Testing

```bash
git clone https://github.com/Marcelhod/agent_tools
cd agent_tools
uv sync
npx @modelcontextprotocol/inspector uv run agent-tools
```
