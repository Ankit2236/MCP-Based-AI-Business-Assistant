
import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import ElicitResult


async def handle_elicitation(context, params):
    """Ask the user before creating a task."""

    print("\n========== HUMAN APPROVAL ==========")
    print(params.message)

    answer = input("\nApprove this task? (yes/no): ").strip().lower()

    if answer == "yes":
        return ElicitResult(
            action="accept",
            content={"approved": True}
        )

    return ElicitResult(action="decline")


async def main():

    server_params = StdioServerParameters(
        command=sys.executable,
        args=["server.py"]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(
            read,
            write,
            elicitation_callback=handle_elicitation
        ) as session:

            await session.initialize()

            print("\nConnected to Business Assistant MCP Server!")

            tools = await session.list_tools()

            print("\nAvailable MCP Tools:")
            for tool in tools.tools:
                print(f"- {tool.name}: {tool.description}")

            # Document Search
            print("\n========== DOCUMENT SEARCH ==========")

            result = await session.call_tool(
                "search_documents_tool",
                arguments={"query": "payment"}
            )

            for item in result.content:
                if hasattr(item, "text"):
                    print(item.text)

            # Project/Task Lookup
            print("\n========== PROJECT/TASK LOOKUP ==========")

            result = await session.call_tool(
                "lookup_project_task_tool",
                arguments={"query": "TASK-005"}
            )

            for item in result.content:
                if hasattr(item, "text"):
                    print(item.text)

            # Create Task with Human Approval
            print("\n========== CREATE TASK ==========")

            result = await session.call_tool(
                "create_task",
                arguments={
                    "project_id": "PROJ-001",
                    "task_name": "Client Approval Test",
                    "description": "Testing task creation through Python MCP Client.",
                    "assigned_to": "Frontend Developer",
                    "priority": "High"
                }
            )

            for item in result.content:
                if hasattr(item, "text"):
                    print(item.text)


if __name__ == "__main__":
    asyncio.run(main())
