from temporalio import activity
import asyncio

@activity.defn
async def process_message_activity(message: str) -> str:
    print(f"Processing message: {message}")
    await asyncio.sleep(2)  # simulating some activity work
    print(f"Activity Completed: {message}")
    return f"Processed {message}"
