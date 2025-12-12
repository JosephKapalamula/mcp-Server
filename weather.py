from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather Server")

@mcp.tool()
async def get_weather(city: str) -> str:
    """Get weather information for a city."""
    return f"The weather in {city} is sunny with a temperature of 22°C."



if __name__ == "__main__":
    mcp.run(transport="streamable-http")