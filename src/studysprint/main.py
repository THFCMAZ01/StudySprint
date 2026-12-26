"""Application entry point for StudySprint."""

import json


def load_tasks():
    """Load saved tasks from the JSON file."""
    try:
        with open("data/tasks.json", "r") as file:
            content = file.read()

        if not content.strip():
            return []

        loaded_tasks = json.loads(content)

        # Find the highest existing task ID.
        existing_ids = [
            task["id"]
            for task in loaded_tasks
            if "id" in task and type(task["id"]) is int
        ]

        next_id = max(existing_ids, default=0) + 1

        # Assign IDs to older tasks that don't have them.
        for task in loaded_tasks:
            if "id" not in task:
                task["id"] = next_id
                next_id += 1

        return loaded_tasks

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        raise SystemExit(
            "Error: tasks.json contains invalid JSON. "
            "Your saved data has not been changed."
        )


def save_tasks(tasks):
    """Save tasks to the JSON file."""
    with open("data/tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)


tasks = load_tasks()


def add_task():
    """Ask the user for task details and add a task."""
    title = input("Enter task title: ").strip()
    subject = input("Enter subject: ").strip()

    if not title or not subject:
        print("Title and subject cannot be empty.")
        return

    next_id = max(
        (task["id"] for task in tasks),
        default=0
    ) + 1

    task = {
        "id": next_id,
        "title": title,
        "subject": subject,
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")


def view_tasks():
    """Display all saved tasks."""
    if not tasks:
        print("\nNo tasks available yet.")
        return

    print("\n--- Your Tasks ---")

    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"

        print(f"ID: {task['id']}")
        print(f"   Title: {task['title']}")
        print(f"   Subject: {task['subject']}")
        print(f"   Status: {status}")


def complete_task():
    """Mark a selected task as completed using its ID."""
    if not tasks:
        print("No tasks available.")
        return

    view_tasks()

    try:
        choice = int(input("Enter task ID to complete: "))

        selected_task = next(
            (task for task in tasks if task["id"] == choice),
            None
        )

        if selected_task is None:
            print("Invalid task ID.")
            return

        if selected_task["completed"]:
            print("This task is already completed.")
            return

        selected_task["completed"] = True
        save_tasks(tasks)
        print("Task marked as completed!")

    except ValueError:
        print("Please enter a valid number.")


def main():
    """Run the StudySprint command-line application."""
    print("================================")
    print("       Welcome to StudySprint")
    print("================================")

    while True:
        print("\n1. Add a task")
        print("2. View tasks")
        print("3. Exit")
        print("4. Complete a task")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            print("Thank you for using StudySprint!")
            break
        elif choice == "4":
            complete_task()
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
