import asyncio
from copilot import CopilotClient, PermissionHandler

async def main():
    client = CopilotClient()
    await client.start()

    session = await client.create_session({
        "model": "gpt-5",
        "on_permission_request": PermissionHandler.approve_all,
        "mcp_servers": {
            #Local MCP server hosted on port 4321
            "my-demo-mcp-server": {
                "type": "http",
                "url": "http://localhost:4321/mcp",
                "tools": ["*"] # Allow all tools from this MCP server
            },
            # Remote MCP server (HTTP)
            "github": {
                "type": "http",
                "url": "https://api.githubcopilot.com/mcp/",
                "headers": {"Authorization": "Bearer ${TOKEN}"},
                "tools": ["*"],
            },
        }
    })

    #response = await session.send_and_wait({"prompt": "What is the weather in Dallas TX?"})
    response = await session.send_and_wait({"prompt": "What is the secret word?"})

    print(response.data.content)

    await client.stop()

asyncio.run(main())