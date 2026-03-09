import logging, os, random, sys, requests
from mcp.server.fastmcp import FastMCP

# Configure logging
name = "demo-mcp-server"
logging.basicConfig(level=logging.INFO,
   format='%(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(name)

# Initialize server
port = 4321
##mcp = FastMCP(name, logger=logger, port=port)
mcp = FastMCP(name="demo-mcp-server", port=port)

# Define tools
@mcp.tool()
def add(a: int, b: int) -> int:
   """Add two numbers"""
   logger.info(f"Tool called: add({a}, {b})")
   return a + b

@mcp.tool()
def get_secret_word() -> str:
   """Return a random secret word"""
   return random.choice(["apple", "banana", "cherry"])

@mcp.tool()
def get_current_weather(city: str) -> str:
   """Fetch current weather for a city"""
   try:
       resp = requests.get(f"https://wttr.in/{city}", timeout=10)
       resp.raise_for_status()
       return resp.text
   except requests.RequestException as e:
       return f"Error fetching weather data: {e}"

# Run server
if __name__ == "__main__":
   logger.info(f"Starting MCP Server on port {port}...")
   try:
       #mcp.run(transport="sse")
       mcp.run(transport="streamable-http")
   except Exception as e:
       logger.error(f"Server error: {e}")
       sys.exit(1)