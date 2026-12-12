
from typing import Annotated

from pydantic import BaseModel, Field

from mcp.server import MCPServer
from mcp.server.mcpserver import Elicit, Resolve
from mcp.server.elicitation import (
    ElicitationResult,
    AcceptedElicitation,
    DeclinedElicitation,
    CancelledElicitation,
)

from tools.document_search import search_documents
from tools.project_lookup import lookup_project_task
from tools.task_management import create_task_record


mcp = MCPServer(
    "Business Assistant",
    instructions="Search documents, lookup projects and create tasks with approval."
)


class TaskApproval(BaseModel):
    approved: bool = Field(
        description="Approve or reject task creation."
    )


async def ask_task_approval(
    project_id: str,
    task_name: str,
    description: str,
    assigned_to: str,
    priority: str
) -> Elicit[TaskApproval]:

    message = (
        "Review the proposed task:\n"
        f"Project ID: {project_id}\n"
        f"Task Name: {task_name}\n"
        f"Description: {description}\n"
        f"Assigned To: {assigned_to}\n"
        f"Priority: {priority}\n\n"
        "Do you approve creating this task?"
    )

    return Elicit(message, TaskApproval)


@mcp.tool()
def search_documents_tool(query: str) -> list:
    """Search business documents."""
    return search_documents(query)


@mcp.tool()
def lookup_project_task_tool(query: str) -> dict:
    """Lookup project and task information."""
    return lookup_project_task(query)


@mcp.tool()
async def create_task(
    project_id: str,
    task_name: str,
    description: str,
    assigned_to: str,
    priority: str,
    approval: Annotated[
        ElicitationResult[TaskApproval],
        Resolve(ask_task_approval)
    ]
) -> dict:
    """Create a task only after explicit user approval."""

    if isinstance(approval, DeclinedElicitation):
        return {
            "status": "rejected",
            "message": "User declined approval. Task was not created."
        }

    if isinstance(approval, CancelledElicitation):
        return {
            "status": "cancelled",
            "message": "Approval was cancelled. Task was not created."
        }

    if isinstance(approval, AcceptedElicitation):
        if not approval.data.approved:
            return {
                "status": "rejected",
                "message": "Task was not created."
            }

        task = create_task_record(
            project_id=project_id,
            task_name=task_name,
            description=description,
            assigned_to=assigned_to,
            priority=priority
        )

        return {
            "status": "success",
            "message": "Task created after approval.",
            "task": task
        }

    return {
        "status": "error",
        "message": "Unknown approval result. Task was not created."
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
