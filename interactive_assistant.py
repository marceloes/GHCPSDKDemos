import asyncio
import random
import sys
from urllib.parse import quote
from copilot import CopilotClient, PermissionHandler
from copilot.tools import define_tool
from copilot.generated.session_events import SessionEventType
from pydantic import BaseModel, Field
import requests

class GetWeatherParams(BaseModel):
    city: str = Field(description="The city to get the weather for")

@define_tool(description="Get the current weather for a city")
async def get_weather(params: GetWeatherParams) -> str:
    city = quote(params.city)
    try:
        resp = requests.get(f"https://wttr.in/{city}", timeout=30)
        resp.raise_for_status()
        return resp.text
    except requests.RequestException as e:
        return f"Error fetching weather data: {e}"
# async def get_weather(params: GetWeatherParams) -> dict:
#     city = params.city

#     conditions = ["sunny", "cloudy", "rainy", "snowy"]
#     temp = random.randint(50, 80)
#     condition = random.choice(conditions)
#     return {"city": city, "temperature": f"{temp}°F", "condition": condition}

async def main():
    client = CopilotClient()
    await client.start()

    session = await client.create_session({
        "model": "gpt-4.1",
        "streaming": True,
        "on_permission_request": PermissionHandler.approve_all,
        "tools": [get_weather]
    })

    def handle_event(event):
        if event.type == SessionEventType.ASSISTANT_MESSAGE_DELTA:
            sys.stdout.write(event.data.delta_content)
            sys.stdout.flush()

    session.on(handle_event)

    print( "🌤️ Weather Assistant (type 'exit' to quit)")
    print( "   Try 'What's the weather in New York?' or 'Compare weather in Paris and Tokyo'")

    while True:
        try:
            user_input = input("\nYou: ")
        except EOFError:
            break

        if user_input.lower() in ['exit', 'quit']:
            print("Goodbye!")
            break

        sys.stdout.write("Assistant: ")
        await session.send_and_wait({"prompt": user_input})
        print("\n---")  # Separator after each response

    await client.stop()

asyncio.run(main())