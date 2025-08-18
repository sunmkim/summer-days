import os
import asyncio
from typing import Optional
from contextlib import AsyncExitStack
from anthropic import Anthropic
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from dotenv import load_dotenv
from constants import MODEL_NAME

load_dotenv()  # load environment variables from .env



class MCPClient:
    def __init__(self):
        self.session: Optional[ClientSession] = None
        self.exit_stack = AsyncExitStack()
        self.model = Anthropic()


    async def connect(self):
        # tell client how to start server by defining server params
        server_params = StdioServerParameters(
            command="uv",
            args=["run", "mcp/server.py"],
            env={"OPENWEATHER_API_KEY": os.getenv("OPENWEATHER_API_KEY")},
        )

        # establish connection as a subprocess and create client sesh with read and write streams
        async with stdio_client(server_params) as (read_stm, write_stm):
            async with ClientSession(read_stm, write_stm) as session:
                # store runtime context session into instance variable
                self.session = session
                
                # initialize connection
                await self.session.initialize()
                
                # list available tools
                resp_list_tools = await self.session.list_tools()
                print("Tools: ", resp_list_tools.tools)


async def main():
    mcp_client = MCPClient()
    await mcp_client.connect()


if __name__ == "__main__":
    asyncio.run(main())