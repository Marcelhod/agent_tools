# Agent Tools (MCP Server)

An MCP (Model Context Protocol) server that lets AI assistants scaffold **FastAPI** projects with **PostgreSQL**, **JWT authentication**, and **Docker** — five tools, one call each.

Works with any MCP client: Claude Desktop, Cursor, Continue, Cline, VS Code.

---

## 🚀 Tools

| Tool | Description |
| :--- | :--- |
| **`scaffold_fullstack`** | Builds the complete stack (**API** + **PostgreSQL** + **JWT Auth** + **Docker**) in one call. |
| **`scaffold_api`** | Creates a `uv`-managed FastAPI project with a `Dockerfile` and `.gitignore`. |
| **`scaffold_database`** | Adds a SQLAlchemy layer (`app/db/session.py`) wired to `DATABASE_URL`. |
| **`scaffold_auth`** | Adds JWT routes (`app/auth/routes.py` with `/register` and `/login`) and mounts them in `app/main.py`. |
| **`scaffold_docker`** | Writes a `docker-compose.yml` for the API and its PostgreSQL service. |

---

## 🛡️ Behaviour

**All-or-nothing builds.** `scaffold_api` and `scaffold_fullstack` build the project in a
temporary staging directory and move it into place only after every step succeeds. If a
step fails, the target path is left untouched — no half-written project for the agent to
work with.

**Failures are errors, not messages.** Tools raise instead of returning strings such as
`"Error: ..."`, so MCP marks the call as an error and the agent sees the reason:

```
Target directory already exists and is not empty: /tmp/x. Choose a new path, or use an
add-on tool (scaffold_database, scaffold_auth, scaffold_docker) to extend an existing project.
```

**Predictable paths.** Creating tools require a path that does not exist yet. Add-on tools
(`scaffold_database`, `scaffold_auth`, `scaffold_docker`) extend an existing project, and
create the base API first if the path is empty. The filesystem root, the home directory and
non-empty targets are refused.

---

## 📋 Prerequisites

* **Python** `>= 3.10`
* **[uv](https://astral.sh)** on `PATH` (the tools call `uv init`, `uv add`, `uv lock`)
* An **MCP-compatible client**

---

## 🛠️ Installation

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

The first run builds the package from GitHub (~40 s); later runs use uv's cache.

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

## 🔧 Development

```bash
git clone https://github.com/Marcelhod/agent_tools
cd agent_tools
uv sync
uv run pytest          # 11 tests, offline (uv is stubbed)
npx @modelcontextprotocol/inspector uv run agent-tools
```

CI runs the same tests on every push.

---

## ⚠️ Limitations

* Scaffolds a **starting point**, not a finished application: no migrations, no tests, no
  real password hashing in the auth routes.
* Requires `uv` on the machine running the server.
* Writes to the local filesystem only.

---

## 📄 License

MIT
