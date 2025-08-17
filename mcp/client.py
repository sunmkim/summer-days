import asyncio
from typing import Optional
from contextlib import AsyncExitStack
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from dotenv import load_dotenv

load_dotenv()  # load environment variables from .env


class MCPClient:
    def __init__(self):
        self.session: Optional[ClientSession] = None
        self.exit_stack = AsyncExitStack()
        self.model = Anthropic()

    async def connect(self, server_url: str):
        server_params = StdioServerParameters(
            command=command,
            args=[server_script_path],
            env=None
        )
        self.session = ClientSession(server_url)