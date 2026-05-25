import json
import os

FILE_NAME = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def task_exists(tasks, title):
    for task in tasks:
        if task["title"].lower() == title.lower():
            return True
    return False


def add_task(tasks):
    title = input("Enter task title: ").strip()

    if not title:
        print("Task title cannot be empty.")
        return
    if task_exists(tasks, title):
        print("Task already exists.")
        return

    priority = input("Enter priority: low / medium / high: ").strip().lower()

    if priority not in ["low", "medium", "high"]:
        print("Invalid priority. Defaulting to low.")
        priority = "low"

    task = {"title": title, "priority": priority, "completed": False}
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully.")


def show_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    for index, task in enumerate(tasks, start=1):
        status = "Done" if task["completed"] else "Pending"
        print(f"{index}. {task["title"]} | {status} | {task["priority"]}")


def delete_task(tasks):
    show_tasks(tasks)
    try:
        task_number = int(input("Enter task number to delete: "))
        if task_number < 1 or task_number > len(tasks):
            print("Invalid task number.")
            return
        removed_task = tasks.pop(task_number - 1)
        save_tasks(tasks)
        print(f"Deleted {removed_task["title"]}")

    except ValueError:
        print("Please enter a valid number.")


def mark_complete(tasks):
    show_tasks(tasks)

    try:
        task_number = int(input("Enter task number to mark complete: "))
        if task_number < 1 or task_number > len(tasks):
            print("Invalid task number.")
            return
        tasks[task_number - 1]["completed"] = True
        save_tasks(tasks)
        print("Task marked as complete.")

    except ValueError:
        print("Please enter a valid number.")


def main():
    tasks = load_tasks()
    while True:
        print("\n --- Task Manager ---")
        print("1. Add Task")
        print("2. Show Tasks")
        print("3. Delete Task")
        print("4. Mark complete")
        print("5. Exit")

        choice = input("choose an option : ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            mark_complete(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please chooose a valid option.")


main()
