"""Application entry point for StudySprint."""


tasks = []


def add_task():
    """Ask the user for task details and add a task."""
    title = input("Enter task title: ").strip()
    subject = input("Enter subject: ").strip()

    if not title or not subject:
        print("Title and subject cannot be empty.")
        return

    task = {
        "title": title,
        "subject": subject,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


def view_tasks():
    """Display all saved tasks."""
    if not tasks:
        print("\nNo tasks available yet.")
        return

    print("\n--- Your Tasks ---")

    for number, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"

        print(f"{number}. {task['title']}")
        print(f"   Subject: {task['subject']}")
        print(f"   Status: {status}")


def complete_task():
    if not tasks:
        print("No tasks available.")
        return

    view_tasks()

    try:
        choice = int(input("Enter task number to complete: "))

        if choice < 1 or choice > len(tasks):
            print("Invalid task number.")
            return
        elif tasks[choice - 1]["completed"]:
            print("This task is already completed.")
            return
        tasks[choice - 1]["completed"] = True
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
