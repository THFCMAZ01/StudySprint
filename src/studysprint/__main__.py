"""Command-line entry point for StudySprint."""

from datetime import date

from studysprint.task import Task


def display_tasks(tasks: list[Task]) -> None:
    """Print all tasks, or an empty-state message."""
    if not tasks:
        print("\nNo tasks yet. Add one to get started.")
        return

    print("\nYour study tasks")
    for task in tasks:
        status = "Done" if task.completed else "Pending"
        deadline = task.due_date.isoformat() if task.due_date else "No deadline"
        print(f"{task.task_id}. [{status}] {task.title} | {task.subject} | Due: {deadline}")


def add_task(tasks: list[Task]) -> None:
    """Collect task details and add a task to the list."""
    title = input("Task title: ").strip()
    if not title:
        print("A task title cannot be empty.")
        return

    subject = input("Subject: ").strip()
    if not subject:
        print("A subject cannot be empty.")
        return

    raw_due_date = input("Due date (YYYY-MM-DD, leave blank if none): ").strip()
    due_date = None
    if raw_due_date:
        try:
            due_date = date.fromisoformat(raw_due_date)
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD, for example 2026-12-08.")
            return

    task_id = max((task.task_id for task in tasks), default=0) + 1
    tasks.append(Task(task_id, title, subject, due_date))
    print("Task added successfully.")


def complete_task(tasks: list[Task]) -> None:
    """Mark a task as completed using its ID."""
    if not tasks:
        print("There are no tasks to complete.")
        return

    display_tasks(tasks)
    raw_task_id = input("\nEnter the task ID to complete: ").strip()
    try:
        task_id = int(raw_task_id)
    except ValueError:
        print("Please enter a valid whole-number task ID.")
        return

    for task in tasks:
        if task.task_id == task_id:
            if task.completed:
                print("That task is already completed.")
            else:
                task.completed = True
                print("Task marked as completed.")
            return

    print("No task found with that ID.")


def main() -> None:
    """Run the StudySprint menu."""
    tasks: list[Task] = []

    while True:
        print("\n=== StudySprint ===")
        print("1. View tasks")
        print("2. Add a task")
        print("3. Complete a task")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            display_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            print("Good luck with your studies. Goodbye!")
            break
        else:
            print("Invalid option. Choose 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
