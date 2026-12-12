
from pydantic import BaseModel, Field
from mcp.server.mcpserver import Elicit


class TaskApproval(BaseModel):
    approved: bool = Field(
        description="Approve or reject creation of this task."
    )


async def request_task_approval(
    project_id: str,
    task_name: str,
    description: str,
    assigned_to: str,
    priority: str
) -> Elicit[TaskApproval]:

    message = (
        "Please review this proposed task:\n"
        f"Project ID: {project_id}\n"
        f"Task Name: {task_name}\n"
        f"Description: {description}\n"
        f"Assigned To: {assigned_to}\n"
        f"Priority: {priority}\n\n"
        "Do you approve creating this task?"
    )

    return Elicit(message, TaskApproval)
