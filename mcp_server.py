import ast
from datetime import datetime

from mcp.server.fastmcp import FastMCP

# Create an MCP server named "Tech Tools"
mcp = FastMCP("Tech Tools")


@mcp.tool()
def check_python_syntax(code: str) -> str:
    """Check if the given Python code has a syntax error."""
    try:
        ast.parse(code)
        return "Syntax is OK"
    except SyntaxError as e:
        return f"Syntax error on line {e.lineno}: {e.msg}"


@mcp.tool()
def get_current_time() -> str:
    """Get the current date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


if __name__ == "__main__":
    mcp.run(transport="stdio")
