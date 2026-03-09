import asyncio
import random
import sys
from copilot import CopilotClient, PermissionHandler
from copilot.tools import define_tool
from copilot.generated.session_events import SessionEventType
#from fastapi import requests
import requests
from pydantic import BaseModel, Field
from urllib.parse import quote

# Define the parameters for the tool using Pydantic
class GetWeatherParams(BaseModel):
    city: str = Field(description="The city to get the weather for")

# Define a tool that Copilto can call
@define_tool(description="Get the current weather for a city")
async def get_weather(params: GetWeatherParams) -> dict:
    city = params.city

    # Simulate getting weather data (replace with real API call)
    conditions = ["sunny", "cloudy", "rainy", "snowy"]
    temp = random.randint(50, 80)
    condition = random.choice(conditions)
    return {"city": city, "temperature": f"{temp}°F", "condition": condition}

@define_tool(description="Get the current weather for a city")
async def get_weather2(params: GetWeatherParams) -> str:
    city = quote(params.city)
    try:
        resp = requests.get(f"https://wttr.in/{city}", timeout=30)
        resp.raise_for_status()
        return resp.text
    except requests.RequestException as e:
        return f"Error fetching weather data: {e}"

async def main():
    client = CopilotClient()
    await client.start()

    # Create a session and register the tool
    session = await client.create_session({
        "model": "gpt-4.1",
        "streaming": True,
        "on_permission_request": PermissionHandler.approve_all,
        "tools": [get_weather2]
    })

    # Handle events to print tool responses
    def handle_event(event):
        if event.type == SessionEventType.ASSISTANT_MESSAGE_DELTA:
            sys.stdout.write(event.data.delta_content)
            sys.stdout.flush()
        if event.type == SessionEventType.SESSION_IDLE:
            print()

    session.on(handle_event)

    # Send a prompt that calls the tool
    await session.send_and_wait({"prompt": "What's the weather in New York?"})

    await client.stop()

asyncio.run(main())