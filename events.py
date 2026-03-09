from copilot import CopilotClient, client
from copilot.generated.session_events import SessionEvent, SessionEventType
import asyncio

async def main():
    client = CopilotClient()
    await client.start()

    #session = client.create_session({"on_permission_request": lambda req, inv: {"kind": "approved"}})
    session = await client.create_session({"model":"gpt-4.1", "streaming": True, "on_permission_request": "PermissionHandler.approve_all"})
    
    # Subscribe to all events in the session
    #unsubscribe = session.on(lambda event: print(f"Received event of type {event.type} with data {event.data}"))
    unsubscribe = session.on(lambda event: print(f"Event: {event.type}, Data: {event.data.content}"))

    await session.send_and_wait({"prompt":"Tell me a joke"})

    # Filter by event type in your handler
    def handle_event(event: SessionEvent) -> None:
        if event.type == SessionEventType.SESSION_IDLE:
            print("Session is idle.")
        elif event.type == SessionEventType.ASSISTANT_MESSAGE:
            print(f"Received assistant message delta: {event.data.content}")

    unsubscribe = session.on(handle_event)

    await session.send_and_wait({"prompt":"Tell me another joke"})
    await client.stop()

    # Later to unsubscribe
    unsubscribe()

asyncio.run(main())