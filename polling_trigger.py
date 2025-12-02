import asyncio
import uuid
from temporalio.client import Client 
    
# Shared in-memory store for events
MESSAGES = []
seen_messages = set()


# Manual trigger: adds a new message
def trigger_manual_event(message: str):
    MESSAGES.append(message)
    
async def poll_for_events():
    client = await Client.connect("localhost:7233")

    while True:
        # checking to see if there is any new message 
        new_messages = [msg for msg in MESSAGES if msg not in seen_messages]

        # if new message is found then define the workflow to temporal client and add the event to task queue
        if new_messages:
            for message in new_messages:
                workflow_id = f"workflow-{uuid.uuid4()}" # create unique workflow id
                print(f"New Event detected by External Polling: {message}")

                try:
                    # when new event is detected then we start the temporal client to define the workflow, task_queue and other arguements
                    # it doesn't run the workflow but completes all the requirements to run the workflow
                    await client.start_workflow(
                        "MessageWorkflow", # which workflow to run
                        message, # what is the content/data/object/payload of the trigger event
                        id=workflow_id, # when new event is generated then a new workflow must be created with unique id
                        task_queue="message-task-queue" # assign this event to task queue so that the worker can execute the workflow
                    )
                except Exception as e:
                    print(f"Workflow start failed: {e}")

                seen_messages.add(message) # marking the events as seen to avoid duplicate workflow execution of the same event
                # currently it is storing the full data/payload but when implementing smart polling we must store only some attribute like timestamp or id or index
                # storing only unique attribute will help us implement smart polling effeciently even if the actual payload is large in volume
                # Even when the polling runs indefinitely, only minimal state of the event is stored, making the process lightweight and resource efficient
        else:
            print("\nNo new event found.")

        await asyncio.sleep(5)  # poll every 5 seconds to check if any new event has been generated or not

# Simulate manual trigger at random intervals
# since the polling restarts in 5 seconds during the polling interval if new event is gereated here defined as MESSAGES then the event will be added to the 
# worker's task queqe and the the worker will execute the workflow that runs the operations defined in the activities
async def simulate_manual_triggers():
    await asyncio.sleep(1)
    trigger_manual_event("\nNew event generated with name Event-1")
    await asyncio.sleep(1)
    trigger_manual_event("\nNew event generated with name Event-2")
    await asyncio.sleep(1)
    trigger_manual_event("\nNew event generated with name Event-3")
    await asyncio.sleep(1)
    trigger_manual_event("\nNew event generated with name Event-4")
    
    # the above 4 will get executed in the first run because it will be generated before the 5 seconds of polling and in another 5 seconds the below will get executed
    
    await asyncio.sleep(1)
    trigger_manual_event("\nNew event generated with name Event-5")
    
    await asyncio.sleep(1)
    trigger_manual_event("\nNew event generated with name Event-6")


async def main():
    # Run polling loop and manual trigger simulator concurrently so that polling and maunal trigger run under the same process otherwise new event won't be triggered
    await asyncio.gather(
        poll_for_events(),
        simulate_manual_triggers()
    )

if __name__ == "__main__":
    asyncio.run(main())