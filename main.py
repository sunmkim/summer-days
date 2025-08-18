import os
import asyncio
from mcp_connect.client import MCPClient


async def main():
    print("Hello from summer-days!")
    mcp_client = MCPClient()
    await mcp_client.connect()


if __name__ == "__main__":
    asyncio.run(main())
