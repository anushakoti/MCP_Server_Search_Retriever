from fastmcp import FastMCP
from tools.web_search_tool import duckduckgo_search
from tools.retrieve_tool import fetch_webside_codebase
import asyncio
import os



mcp = FastMCP(name="LocalMCPServer")
mcp.add_tool(duckduckgo_search)
mcp.add_tool(fetch_webside_codebase)
async def main():
    print("FastMCP server initialized with name: LocalMCPServer")
    print("Server running at: http://localhost:8000")
    print("MCP endpoint: http://localhost:8000/mcp")
    await mcp.run_async(transport="http", host="0.0.0.0", port=8000)

if __name__ == "__main__":
    asyncio.run(main())