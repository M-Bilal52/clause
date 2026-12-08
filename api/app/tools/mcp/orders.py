import sys
from langchain.mcp import MCPAdapter

from app.core.config import get_settings

settings = get_settings()
SERVER = {"mcpServers": {"orders": {
    "command": sys.executable,
    "args": ["-m","mcp_servers.orders_server"],
    "env": {"CLAUSE_DATABASE_URI": settings.database_uri},
}}}

#MCP Client
def orders_mcp() -> MCPAdapter:
    return MCPAdapter(target=SERVER)

# if __name__ == "__main__":
#     pass