import asyncio
import os
from copilot import CopilotClient, PermissionHandler
from azure.identity import DefaultAzureCredential
from copilot.generated.session_events import SessionEventType

# Connect to model using default credential object
credential = DefaultAzureCredential()
#FOUNDRY_MODEL_URL = "https://marcelos-aifoundry-rsc.cognitiveservices.azure.com/openai/deployments/Mistral-Large-3/chat/completions?api-version=2024-05-01-preview"
FOUNDRY_MODEL_URL = "https://marcelos-aifoundry-rsc.cognitiveservices.azure.com/openai/deployments/gpt-4o/chat/completions?api-version=2024-05-01-preview"

async def main():
    client = CopilotClient()
    await client.start()

    session = await client.create_session({
        "model": "gpt-4o",
        "streaming": True,
        "on_permission_request": PermissionHandler.approve_all,
        "provider": {
            "type": "azure",
            "base_url": FOUNDRY_MODEL_URL,
            #"wire_api": "responses",
            "wire_api": "completions",
            "credential": credential
        }
    })

    done = asyncio.Event()

    def on_event(event):
        if event.type == SessionEventType.ASSISTANT_MESSAGE:
            print(event.data.content)
        elif event.type == SessionEventType.ASSISTANT_MESSAGE_DELTA:
            print(f"Received event: {event.type} with data: {event.data.delta_content}", end='', flush=True)
        elif event.type == SessionEventType.SESSION_IDLE:
            done.set()
        else:
            print(f"Received event: {event.type} with data: {event.data.content}")

    session.on(on_event)
    await session.send({"prompt": "What is 2 + 3?"})
    await done.wait()

    await session.abort()  # Abort the session to clean up resources
    await client.stop()
    
asyncio.run(main())