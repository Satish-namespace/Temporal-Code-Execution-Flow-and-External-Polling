import asyncio
from temporalio.worker import Worker
from temporalio.client import Client
from workflow_test import MessageWorkflow
from activity_test import process_message_activity

async def main():
    client = await Client.connect("localhost:7233")
    worker = Worker(
        client,
        task_queue="message-task-queue",
        workflows=[MessageWorkflow],
        activities=[process_message_activity]
    )
    print("Worker started...")
    await worker.run()

if __name__ == "__main__":
    asyncio.run(main())
