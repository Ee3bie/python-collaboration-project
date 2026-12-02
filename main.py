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

