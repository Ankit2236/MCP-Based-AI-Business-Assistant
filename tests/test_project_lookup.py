
from tools.project_lookup import lookup_project_task

# Test 1: Search project
print("\n========== PROJECT SEARCH ==========")

result = lookup_project_task("PROJ-002")

print(result)


# Test 2: Search task
print("\n========== TASK SEARCH ==========")

result = lookup_project_task("TASK-002")

print(result)
