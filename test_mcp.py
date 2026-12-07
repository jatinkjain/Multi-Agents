import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    # How to start our MCP server
    server = StdioServerParameters(command=sys.executable, args=["mcp_server.py"])

    # Connect to the server
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # 1. Ask the server: what tools do you have?
            tools = await session.list_tools()
            for tool in tools.tools:
                print("Tool:", tool.name, "-", tool.description)

            # 2. Call a tool with BAD code
            result = await session.call_tool(
                "check_python_syntax", {"code": "print('hello'"}
            )
            print("Result:", result.content[0].text)

            # 3. Call a tool with GOOD code
            result = await session.call_tool(
                "check_python_syntax", {"code": "print('hello')"}
            )
            print("Result:", result.content[0].text)


asyncio.run(main())
