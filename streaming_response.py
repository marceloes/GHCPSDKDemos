import asyncio
import sys
from copilot import CopilotClient
from copilot.generated.session_events import SessionEventType


async def main():
    client = CopilotClient()
    await client.start()

    session = await client.create_session({"model":"gpt-4.1", "streaming": True, "on_permission_request": "PermissionHandler.approve_all"})
    
    def handle_event(event):
        if event.type == SessionEventType.ASSISTANT_MESSAGE_DELTA:
            #print(f"Delta content: {event.data.delta_content}", flush=True, end="\n")         
            print(f"{event.data.delta_content}", flush=True, end="")         
        elif event.type == SessionEventType.SESSION_IDLE:
            print()
        elif event.type == SessionEventType.ASSISTANT_MESSAGE:
            print(f"\n\nFull content: {event.data.content}", flush=True, end="\n")

    session.on(handle_event)

    await session.send_and_wait({"prompt":"Tell me a very long joke"})

    await client.stop()

asyncio.run(main())