import os
import asyncio
from typing import Optional
from contextlib import AsyncExitStack
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_mcp_adapters.tools import load_mcp_tools
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

load_dotenv()  # load environment variables from .env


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
        

    async def cleanup(self):
        """ Clean up resources """
        await self.exit_stack.aclose()

    async def get_tools(self):
        """ Fetch list of all tools available from MCP server """
        # list available tools
        print("Getting all available tools...")
        available_tools = await load_mcp_tools(self.mcp_session)
        return available_tools


async def main():
    mcp_client = MCPClient()
    await mcp_client.connect()
    tools = await mcp_client.get_tools()

    # create ReAct agent
    agent = create_react_agent(
        "anthropic:claude-3-7-sonnet-latest",
        tools
    )

    # invoke agent
    air_quality_response = await agent.ainvoke(
        {
            "messages": [{
                "role": "user", 
                "content": "Given the current weather and air quality in Cambridge, MA, US right now, should I go running outside?"
            }]
        }
    )
    
    for m in air_quality_response['messages']:
        m.pretty_print()

    await mcp_client.cleanup()

if __name__ == "__main__":
    asyncio.run(main())
