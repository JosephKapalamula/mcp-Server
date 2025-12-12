from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
import os 
import asyncio

async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mathserver.py"],
                "transport": "stdio"
            },
            "weather": {
                "url": "http://127.0.0.1:8000/mcp",
                "transport": "streamable_http"
            }
        }
    )
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
    tools = await client.get_tools()
    print("Available tools:", tools)
    model = ChatGroq(model=os.getenv("MODEL"))
    agent = create_agent(model, tools=tools)
    # Use ainvoke and await it
    math_response = await agent.ainvoke({
        "messages": [{
            "role": "user", 
            "content": "What is (3+5)*2?"
        }]
    })
    print("Math response:", math_response["messages"][-1].content)
if __name__ == "__main__":
    asyncio.run(main())
