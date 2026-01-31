import asyncio
from app.core.telemetry import TelemetryEvent, DecisionOutcome
from app.integration.bucket import bucket_sink
import uuid

async def verify():
    print("Creating REPLAY_DETECTED event...")
    event = TelemetryEvent(
        event_id=str(uuid.uuid4()),
        request_id=str(uuid.uuid4()),
        outcome=DecisionOutcome.REPLAY_DETECTED,
        reason="Verification Replay",
        subject="verifier",
        resource="/verify",
        client_ip="127.0.0.1"
    )
    print("Emitting event...")
    try:
        await bucket_sink.emit(event)
        print("Event emitted successfully.")
    except Exception as e:
        print(f"Failed to emit event: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(verify())
