import asyncio
import sys
from langgraph.types import Command
from mcp_client import connect, disconnect, discover_tools
from graph import build_graph

async def main():
    if sys.version_info < (3, 11):
        raise SystemExit(
            "Day 16 requires Python 3.11 or newer for LangGraph async interrupts. "
            "Activate the Python 3.11+ virtual environment and try again."
        )

    client = await connect()
    try:
        tools = await discover_tools(client)
        print(f"Available Tools: {[t.name for t in tools]}")

        app = build_graph(tools, client)

        user_task = input("\nEnter your task: ").strip()
        if not user_task:
            user_task = "Give me the current time"

        initial_state = {
            "user_request": user_task,
            "current_step": 0,
            "max_steps": 5,
            "action": "",
            "actions": [],
            "observations": [],
            "finished": False,
            "final_answer": "",
            "approval": None
        }

        config = {"configurable": {"thread_id": "session_001"}}

        await app.ainvoke(initial_state, config=config)

        while True:
            current_state = app.get_state(config)

            if not current_state.next:
                break

            tasks = current_state.tasks
            if not tasks or not tasks[0].interrupts:
                break

            interrupt_info = tasks[0].interrupts[0].value
            print(f"\n--- HUMAN APPROVAL NEEDED ---")
            print(interrupt_info["question"])
            
            user_choice = input("Do you approve? (yes/no): ").strip().lower()

            await app.ainvoke(Command(resume=user_choice), config=config)

        final_state = app.get_state(config).values
        print("\n" + "="*50)
        print("FINAL ANSWER:")
        print(final_state.get("final_answer", "No answer was produced."))
        print("="*50)

    finally:
        await disconnect(client)

if __name__ == "__main__":
    asyncio.run(main())