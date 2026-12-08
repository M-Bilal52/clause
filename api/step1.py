import asyncio
from langchain.mcp import MCPAdapter
from langchain.agents import create_agent
from langchain.messages import HumanMessage

from app.llm.models import get_chat_model
from app.core.config import get_settings


SERVER = {"mcpServers": {"postgres": {
    "command": "uvx",
    "args": ["--overrides", "fix.txt", "postgres-mcp@0.3.0"],
    "env": {"DATABASE_URI": "postgresql://postgres:Bilal%2007@localhost:5432/test"}
}}}


# async def main() -> None:
#     async with MCPAdapter(target=SERVER) as mcp:
#         tools = await mcp.list_tools() # MCP tools
#         for tool in tools:
#             print(tool.name)

# async def main() -> None:
#     async with MCPAdapter(target=SERVER) as mcp:
#         tools = {tool.name: tool for tool in await mcp.list_tools()}  # MCP tools
#         result = await tools["execute_sql"].ainvoke(input={"sql": "SELECT * FROM orders;"})
#         print(result)

async def main() -> None:
    async with MCPAdapter(target=SERVER) as mcp:
        mcp_tools = await mcp.list_tools()  # MCP tools

        agent = create_agent(
            model=get_chat_model(settings=get_settings()),
            tools=mcp_tools,
            system_prompt=""
        )

        query = "WHERE is the order Scom20261001?"
        result = await agent.ainvoke(input={"messages": [HumanMessage(content=query)]})
        print(result["messages"][-1].text)
            
       


if __name__ == "__main__":
    asyncio.run(main())

# 9 tools