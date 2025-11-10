# CLI Study Scheduler

A lightweight command-line interface (CLI) tool built with Python to help manage your weekly study plan. It stores daily study tasks (subjects, topics, and time slots) in a local JSON file, allowing you to view or update them easily from your terminal. This tool works completely offline, with no UI, no internet dependencies, and no APIs.

## Features

*   **View Today's Schedule:** Quickly see what you need to study on the current day.
*   **View Specific Day:** Check the study plan for any day of the week.
*   **View Full Week:** Get an overview of all tasks scheduled for the entire week.
*   **Add Task:** Easily add new study sessions with time, subject, and topic details.
*   **Delete Task:** Remove tasks by specifying the day and its index.

## File Structure

```
/Productive_app/
│
├── plan/                     ← Main application package (formerly study_planner)
│   ├── study_schedule.json   ← Stores the weekly plan data
│   ├── study.py              ← Main CLI entry point
│   ├── schedule_manager.py   ← Core logic for add/view/delete operations
│   ├── file_handler.py       ← Handles reading/writing JSON safely
│   ├── __init__.py           ← Makes 'plan' a Python package
│   └── __main__.py           ← Allows running the package directly
└── README.md                 ← This documentation file
```

## Data Format (`plan/study_schedule.json`)

The study schedule is stored in a JSON file with the following structure:

```json
{
  "Monday": [
    {"time": "4pm-6pm", "subject": "AI/ML", "topic": "Clustering"},
    {"time": "7pm-9pm", "subject": "DSA", "topic": "Arrays"}
  ],
  "Tuesday": [
    {"time": "5pm-7pm", "subject": "Cloud Computing", "topic": "Virtualization"}
  ],
  "Wednesday": [],
  "Thursday": [],
  "Friday": [],
  "Saturday": [],
  "Sunday": []
}
```

## How to Use

### Prerequisites

*   Python 3.x installed on your system.

### Installation

1.  **Clone the repository (or download the files):**
    ```bash
    # If you have Git installed
    git clone <YOUR_REPOSITORY_URL>
    cd Productive_app
    ```
    If you downloaded the files manually, navigate to the `Productive_app` directory.

2.  **Ensure the `plan` directory is present:** Make sure the `plan` directory (containing `study.py`, `schedule_manager.py`, etc.) is directly inside your `Productive_app` directory.

### Running Commands

All commands should be run from the `Productive_app` directory (the parent directory of `plan`).

**1. View Today's Schedule**
   *   **Purpose:** Displays the study tasks scheduled for the current day.
   *   **Command:**
     ```bash
     python -m plan today
     ```
   *   **Example Output:**
     ```
     📅 Monday's Study Plan
     ───────────────────────────
     1. 4pm–6pm → AI/ML — Clustering
     2. 7pm–9pm → DSA — Arrays
     ───────────────────────────
     ```

**2. View Specific Day's Schedule**
   *   **Purpose:** Displays the study tasks for a particular day of the week.
   *   **Command:**
     ```bash
     python -m plan show <DAY_OF_WEEK>
     ```
     (Replace `<DAY_OF_WEEK>` with `Monday`, `Tuesday`, `Wednesday`, etc.)
   *   **Example:**
     ```bash
     python -m plan show Monday
     ```
   *   **Example Output:**
     ```
     📅 Monday's Study Plan
     ───────────────────────────
     1. 4pm–6pm → AI/ML — Clustering
     2. 7pm–9pm → DSA — Arrays
     ───────────────────────────
     ```

**3. View Full Week's Schedule**
   *   **Purpose:** Displays all study tasks for the entire week, grouped by day.
   *   **Command:**
     ```bash
     python -m plan week
     ```
   *   **Example Output:**
     ```
     📅 Monday
       4pm–6pm → AI/ML — Clustering
       7pm–9pm → DSA — Arrays
     📅 Tuesday
       5pm–7pm → Cloud — Virtualization
     ```

**4. Add Task**
   *   **Purpose:** Adds a new study task to a specified day.
   *   **Command:**
     ```bash
     python -m plan add <DAY_OF_WEEK> <TIME_SLOT> "<SUBJECT>" "<TOPIC>"
     ```
     (Remember to quote multi-word subjects and topics.)
   *   **Example:**
     ```bash
     python -m plan add Wednesday "5pm-7pm" "Cloud Computing" "Virtualization"
     ```
   *   **Example Output:**
     ```
     ✅ Added task for Wednesday: Cloud Computing — Virtualization
     ```

**5. Delete Task**
   *   **Purpose:** Removes a study task from a specified day using its 1-based index.
   *   **Command:**
     ```bash
     python -m plan delete <DAY_OF_WEEK> <TASK_INDEX>
     ```
     (The `<TASK_INDEX>` is the number displayed next to the task when you view a day's schedule, starting from 1.)
   *   **Example:**
     ```bash
     python -m plan delete Monday 1
     ```
   *   **Example Output:**
     ```
     🗑 Removed: AI/ML — Clustering from Monday
     ```

### Important Note on Editing Tasks

The scheduler does not have a direct 'edit' command. To modify an existing task, you should:
1.  `delete` the old task using its index.
2.  `add` the new or updated task with the desired details.

## Contributing

Feel free to fork the repository and submit pull requests.

## License

This project is open source and available under the [MIT License](LICENSE).
