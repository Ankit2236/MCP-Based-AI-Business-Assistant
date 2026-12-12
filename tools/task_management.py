
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

TASKS_FILE = BASE_DIR / "data" / "tasks.json"
PROJECTS_FILE = BASE_DIR / "data" / "projects.json"


def create_task_record(
    project_id: str,
    task_name: str,
    description: str,
    assigned_to: str,
    priority: str
) -> dict:
    """Create and save a new task record."""

    with open(PROJECTS_FILE, "r", encoding="utf-8") as file:
        projects = json.load(file)

    project_exists = any(
        project["project_id"] == project_id
        for project in projects
    )

    if not project_exists:
        raise ValueError("Project ID does not exist.")

    with open(TASKS_FILE, "r", encoding="utf-8") as file:
        tasks = json.load(file)

    next_number = max(
        [int(task["task_id"].split("-")[1]) for task in tasks],
        default=0
    ) + 1

    new_task = {
        "task_id": f"TASK-{next_number:03d}",
        "project_id": project_id,
        "task_name": task_name,
        "description": description,
        "status": "Pending",
        "assigned_to": assigned_to,
        "priority": priority
    }

    tasks.append(new_task)

    with open(TASKS_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)

    return new_task
