from storage import load_tasks, save_tasks


def add_task(title):
    """Add a new task."""
    tasks = load_tasks()
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "done": False, "priority": "normal"
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"✓ Added: '{title}'")


def list_tasks():
    """Print all tasks."""
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet. Add one!")
        return
    print("\n--- Your Tasks ---")
    for task in tasks:
        status = "✓" if task["done"] else "○"
        priority = task.get("priority", "normal")
        print(f"  [{task['id']}] {status} [{priority}] {task['title']}")
    print()


def complete_task(task_id):
    """Mark a task as done."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            print(f"✓ Completed: '{task['title']}'")
            return
    print(f"Task {task_id} not found.")


def delete_task(task_id):
    """Delete a task by id."""
    tasks = load_tasks()
    original_count = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]
    if len(tasks) == original_count:
        print(f"Task {task_id} not found.")
        return
    save_tasks(tasks)
    print(f"Deleted task {task_id}.")
