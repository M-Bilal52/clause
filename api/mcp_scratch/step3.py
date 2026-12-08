import asyncio
from pathlib import Path
from langchain import mcp
from langchain.mcp import MCPAdapter
from langchain.messages import HumanMessage

from app.llm.models import get_chat_model
from app.core.config import get_settings

# async def main() -> None:
#    async with MCPAdapter(target=Path("orders_server.py")) as mcp:
#         tools = {tool.name: tool for tool in await mcp.list_tools()}  # MCP tools
#         result = await tools["get_orders"].ainvoke(input={"order_id": "Scom20261001"})
#         print(result)

async def main() -> None:
    async with MCPAdapter(target=Path("orders_server.py")) as mcp:
        orders_mcp_tools = await mcp.list_tools()  # MCP tools

        orders_agent = create_agent(
            model=get_chat_model(settings=get_settings()),
            tools=orders_mcp_tools,
            system_prompt=""
        )

        query = "WHERE is the order Scom20261001?"
        result = await agent.ainvoke(input={"messages": [mcp.HumanMessage( content=query)]})
        print(result["messages"][-1].text)
if __name__ == "__main__":
    asyncio.run(main=main())
