# Agent Tools (MCP Server)

An MCP (Model Context Protocol) server that empowers AI assistants like **Continue**, **Cursor**, and **Claude Desktop** to scaffold production-ready **FastAPI** applications with **PostgreSQL**, **JWT authentication**, and **Docker**.

---

## 🚀 Available Tools

| Tool | Description |
| :--- | :--- |
| **`scaffold_api`** | Initializes a `uv`-managed FastAPI project structure. |
| **`scaffold_database`** | Injects a PostgreSQL database layer using SQLAlchemy (auto-heals by running `scaffold_api` if needed). |
| **`scaffold_auth`** | Configures JWT authentication routes (`/register`, `/login`). |
| **`scaffold_docker`** | Generates a `docker-compose.yml` file for the service and database. |
| **`scaffold_fullstack`** | Scaffolds the complete stack (`API` + `PostgreSQL` + `JWT Auth` + `Docker`) in a single command. |


---

## 📋 Prerequisites

* **Python** `>= 3.10`
* **[uv](https://astral.sh)** for execution and project management
* An **MCP-compatible client** (Continue, Cursor, Claude Desktop)

---

## 🛠️ Installation & Configuration

Run the server directly via `uvx` in your client configuration:

### Continue (VS Code) — `config.yaml`
```yaml
mcpServers:
  - name: Agent tools
    command: uvx
    args:
      - "--from"
      - "git+https://github.com"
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
        "git+https://github.com",
        "agent-tools"
      ]
    }
  }
}
```

---

## 💡 Example Prompts

* *"Create a new FastAPI backend called `hr-agent` inside `projects`."*
* *"Add a PostgreSQL database, JWT authentication, and Docker setup to `projects/hr-agent`."*

---

## 📂 Generated Project Structure

```text
projects/hr-agent/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── auth.py
│   └── routers/
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
└── uv.lock
```

---

## 🔧 Local Development

```bash
git clone https://github.com
cd agent_tools
uv sync
npx @modelcontextprotocol/inspector uv run agent-tools
```
