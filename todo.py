"""Simple To-Do List app (command line). Tasks are saved in tasks.json."""
import json
from pathlib import Path

FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    if FILE.exists():
        try:
            return json.loads(FILE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print("Could not read tasks.json, starting with an empty list.")
    return []


def save_tasks(tasks):
    FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet.")
        return
    print("\nYour tasks:")
    for number, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        print(f"  {number}. [{mark}] {task['title']}")


def ask_number(tasks, prompt):
    """Ask for a task number and return its index, or None if invalid."""
    try:
        index = int(input(prompt)) - 1
    except ValueError:
        print("Please enter a number.")
        return None
    if not 0 <= index < len(tasks):
        print("That task number does not exist.")
        return None
    return index


def main():
    tasks = load_tasks()
    while True:
        print("\n=== To-Do List ===")
        print("1. Show tasks")
        print("2. Add task")
        print("3. Mark task as done")
        print("4. Delete task")
        print("5. Quit")
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            title = input("Task: ").strip()
            if title:
                tasks.append({"title": title, "done": False})
                save_tasks(tasks)
                print("Task added.")
            else:
                print("Task cannot be empty.")
        elif choice == "3":
            show_tasks(tasks)
            index = ask_number(tasks, "Task number to mark as done: ")
            if index is not None:
                tasks[index]["done"] = True
                save_tasks(tasks)
                print("Task marked as done.")
        elif choice == "4":
            show_tasks(tasks)
            index = ask_number(tasks, "Task number to delete: ")
            if index is not None:
                removed = tasks.pop(index)
                save_tasks(tasks)
                print(f"Deleted: {removed['title']}")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
