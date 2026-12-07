import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# Full path of our MCP server file
SERVER_PATH = str(Path(__file__).parent / "mcp_server.py")


async def call_mcp_tool(tool_name, arguments):
    """Start the MCP server, call one tool and return its text result."""
    server = StdioServerParameters(command=sys.executable, args=[SERVER_PATH])

    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            result = await session.call_tool(tool_name, arguments)
            return result.content[0].text


def check_syntax(code):
    """Check Python code using the MCP tool 'check_python_syntax'."""
    try:
        return asyncio.run(call_mcp_tool("check_python_syntax", {"code": code}))
    except Exception:
        return "Syntax check is not available right now"
