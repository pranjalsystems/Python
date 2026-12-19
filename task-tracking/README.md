# JSON Task Tracker CLI

A lightweight command-line to-do manager written in Python that persists tasks locally in `data.json`.

---

## Features

- **Create & Reset Lists:** Initialize a fresh task list interactively (enter a number to stop adding tasks).
- **Append Tasks:** Add new tasks to your existing list without overwriting saved entries.
- **Checklist View:** Displays pending (`-[ ]`) and completed (`-[x]`) tasks cleanly in the terminal.
- **Batch Status Updates:** Update multiple tasks at once using comma-separated index numbers (e.g., `0, 2`).
- **Safe File Handling:** Resolves `data.json` relative to the script path and recovers automatically if the file is missing or empty.

---

## How to Run

From inside the `task-tracking` folder:

```bash
python todo.py
```

---

## Sample Usage

```text
------------TODO------------
    1)Create New
    2)Add Task
    3)View Todo
    4)Change Task Status
    5)Exit

Select: 3
-[ ]5Km Run
-[x]MFC
-[ ]Organisational Behaviour
-[x]Python
```

---

## Data Storage Format (`data.json`)

Tasks are stored as `[task_name, status]` pairs (`"Y"` for completed, `"N"` for pending):

```json
[
    [
        "5Km Run",
        "N"
    ],
    [
        "MFC",
        "Y"
    ]
]
```

---

## Tech Stack

- **Language:** Python 3.8+
- **Modules:** `json`, `os` (standard library only)
