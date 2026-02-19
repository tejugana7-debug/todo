import json
import os

TASKS_FILE = "tasks.json"

def load_tasks():
    """Loads tasks from the JSON file."""
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def save_tasks(tasks):
    """Saves tasks to the JSON file."""
    try:
        with open(TASKS_FILE, "w") as f:
            json.dump(tasks, f, indent=4)
    except IOError as e:
        print(f"Error saving tasks: {e}")

def add_task(tasks):
    """Adds a new task."""
    title = input("Enter task description: ").strip()
    if title:
        # Generate a simple ID based on max existing ID + 1
        new_id = 1
        if tasks:
            new_id = max(t["id"] for t in tasks) + 1
        
        task = {"id": new_id, "title": title, "completed": False}
        tasks.append(task)
        save_tasks(tasks)
        print(f"Task '{title}' added.")
    else:
        print("Task description cannot be empty.")

def view_tasks(tasks):
    """Displays all tasks."""
    if not tasks:
        print("No tasks found.")
        return

    print("\n--- To-Do List ---")
    for task in tasks:
        status = "[x]" if task["completed"] else "[ ]"
        print(f"{task['id']}. {status} {task['title']}")
    print("------------------\n")

def complete_task(tasks):
    """Marks a task as complete."""
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_id = int(input("Enter ID of task to complete: "))
        for task in tasks:
            if task["id"] == task_id:
                task["completed"] = True
                save_tasks(tasks)
                print(f"Task {task_id} marked as complete.")
                return
        print("Task not found.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def delete_task(tasks):
    """Deletes a task."""
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_id = int(input("Enter ID of task to delete: "))
        for i, task in enumerate(tasks):
            if task["id"] == task_id:
                deleted_task = tasks.pop(i)
                save_tasks(tasks)
                print(f"Task '{deleted_task['title']}' deleted.")
                return
        print("Task not found.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def main():
    tasks = load_tasks()

    while True:
        print("\n=== To-Do App ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            complete_task(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
