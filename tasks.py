tasks = []


def add_task(task: str) -> str:
    """Add a task to the user's task list."""
    tasks.append(task)
    return f"Task added: {task}"


def show_tasks() -> str:
    """Show all tasks."""
    if not tasks:
        return "You have no tasks."

    result = "Your tasks:\n"

    for i, task in enumerate(tasks, start=1):
        result += f"{i}. {task}\n"

    return result