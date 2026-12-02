# Python Collaboration Project - To-Do List

A command-line To-Do List app written in Python by a group using Git and
GitHub (branching, pull requests, and merging).

## Features
- Show tasks, add a task
- Mark a task as done, delete a task
- Tasks are saved automatically in `tasks.json`

## Requirements
- Python 3.8 or newer (no extra packages needed)

## How to run
```bash
git clone https://github.com/<maintainer-username>/<repository-name>.git
cd <repository-name>
python main.py
```
On some systems use `python3 main.py`.

## Project structure
| File | Purpose | Member |
|------|---------|--------|
| `main.py`, `storage.py`, `helpers.py` | Menu loop, save/load, shared helpers | Person 1 (Maintainer) |
| `task_actions.py` | Show tasks, add task | Person 2 |
| `task_updates.py` | Mark done, delete task | Person 3 |
