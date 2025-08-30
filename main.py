import asyncio
import tomllib
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from src.model import get_model

async def main():
    client = MultiServerMCPClient(
        {
            "filesystem": {
                "command": "npx",
                "args": [
                    "-y", 
                    "@modelcontextprotocol/server-filesystem", 
                    "path"
                  ],
                "transport": "stdio",
            }
        }
    )

    tools = await client.get_tools()

    model = get_model()

    with open("prompts.toml", "rb") as f:
        prompts = tomllib.load(f)
    
    prompt = prompts["download_folder_organizer"]["content"]

    agent = create_react_agent(model, tools, prompt=prompt)

    res = await agent.ainvoke({
        "messages": [{"role": "user", "content": "ダウンロードディレクトリにあるファイルを教えて．削除対象・移動対象のファイルがあれば実行して．削除するか悩んでる奴は削除でokです"}]
    })
    print(res["messages"][-1].content)

asyncio.run(main())
