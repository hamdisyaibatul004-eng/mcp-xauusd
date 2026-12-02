
from mcp.server.fastmcp import FastMCP
import os

mcp = FastMCP(
    "XAUUSD MCP",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", 8000))
)

@mcp.tool()
def server_status():
    """Memeriksa apakah server MCP XAUUSD aktif."""
    return {
        "status": "online",
        "server": "XAUUSD MCP",
        "message": "MCP siap menerima permintaan."
    }

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
