import asyncio
from mcp_connect.client import MCPClient
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

load_dotenv()  # load environment variables from .env


async def main():
    # create mcp client instance to connect to mcp server
    mcp_client = MCPClient()
    await mcp_client.connect()
    tools = await mcp_client.get_tools()

    # create ReAct agent with MCP server tools
    agent = create_react_agent(
        "anthropic:claude-3-7-sonnet-latest",
        tools
    )

    # invoke agent
    air_quality_response = await agent.ainvoke(
        {
            "messages": [{
                "role": "user", 
                "content": "Given the current weather and air quality in Doha, Qatar right now, should I go running outside?"
            }]
        }
    )
    
    for m in air_quality_response['messages']:
        m.pretty_print()

    await mcp_client.cleanup()

if __name__ == "__main__":
    asyncio.run(main())
