import os
from typing import Optional
from contextlib import AsyncExitStack
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_mcp_adapters.tools import load_mcp_tools



class MCPClient():
    def __init__(self):
        self.mcp_session: Optional[ClientSession] = None
        self.exit_stack = AsyncExitStack()

    async def connect(self):
        """ Connect to MCP server """
        # tell client how to start server by defining server params
        server_params = StdioServerParameters(
            command="uv",
            args=["run", "mcp_connect/server.py"],
            env={"OPENWEATHER_API_KEY": os.getenv("OPENWEATHER_API_KEY")},
        )

        # establish connection as a subprocess and create client session with read and write streams
        self.read_strm, self.write_strm = await self.exit_stack.enter_async_context(stdio_client(server_params))
        
        # creat MCP client session 
        self.mcp_session = await self.exit_stack.enter_async_context(ClientSession(self.read_strm, self.write_strm))

        # initialize connection
        await self.mcp_session.initialize()
        
    async def get_tools(self):
        """ Fetch list of all tools available from MCP server """
        # list available tools
        print("Getting all available tools...")
        available_tools = await load_mcp_tools(self.mcp_session)
        return available_tools
    
    async def cleanup(self):
        """ Clean up resources """
        await self.exit_stack.aclose()