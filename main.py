import os
import asyncio
from mcp_connect.client import MCPClient
from anthropic import Anthropic

async def main():
    print("Hello from summer-days!")
    MODEL_NAME = "claude-sonnet-4-20250514"    
    mcp_client = MCPClient()
    await mcp_client.connect()


if __name__ == "__main__":
    asyncio.run(main())
