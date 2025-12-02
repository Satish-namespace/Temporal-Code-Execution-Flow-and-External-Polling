from temporalio import workflow
from datetime import timedelta

@workflow.defn
class MessageWorkflow:
    @workflow.run
    async def run(self, message: str):
        
        print(f"\nWorkflow started for message: {message}")
        print(f"----------------------------------------")
        # Call activity
        result = await workflow.execute_activity(
            "process_message_activity",
            message,
            start_to_close_timeout=timedelta(seconds=30)
        )
        print(f"-----------------------------------------")
        print(f"Workflow finished for message: {message} | Result: {result}")
