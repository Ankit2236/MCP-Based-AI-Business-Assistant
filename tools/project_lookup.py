
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

PROJECTS_FILE = BASE_DIR / "data" / "projects.json"
TASKS_FILE = BASE_DIR / "data" / "tasks.json"


def lookup_project_task(query: str) -> dict:
    """Search projects and tasks using IDs or keywords."""

    with open(PROJECTS_FILE, "r", encoding="utf-8") as file:
        projects = json.load(file)

    with open(TASKS_FILE, "r", encoding="utf-8") as file:
        tasks = json.load(file)

    query = query.lower().strip()

    matching_projects = []
    matching_tasks = []

    # Search projects
    for project in projects:
        searchable_text = " ".join(str(value) for value in project.values()).lower()

        if query in searchable_text:
            matching_projects.append(project)

    # Search tasks
    for task in tasks:
        searchable_text = " ".join(str(value) for value in task.values()).lower()

        if query in searchable_text:
            matching_tasks.append(task)

    return {
        "projects": matching_projects,
        "tasks": matching_tasks
    }
