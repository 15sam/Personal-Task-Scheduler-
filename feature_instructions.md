Before running any command, ensure you are in the directory:
C:\Users\Public\Tech\Productive_app

🗓️ 1. View Today’s Schedule

Purpose:
Displays the study tasks scheduled for the current day.

Command:

python -m plan today


Example Output:

📅 Monday's Study Plan
───────────────────────────
1. 4pm–6pm → AI/ML — Clustering
2. 7pm–9pm → DSA — Arrays
───────────────────────────

📅 2. View a Specific Day’s Schedule

Purpose:
Shows the study plan for a specific day of the week.

Command:

python -m plan show <DAY_OF_WEEK>


Replace <DAY_OF_WEEK> with the day name, e.g. Monday, Tuesday, etc.

Example:

python -m plan show Monday


Example Output:

📅 Monday's Study Plan
───────────────────────────
1. 4pm–6pm → AI/ML — Clustering
2. 7pm–9pm → DSA — Arrays
───────────────────────────

📆 3. View the Full Week’s Schedule

Purpose:
Displays all study tasks for the week, grouped by day.

Command:

python -m plan week


Example Output:

📅 Monday
  4pm–6pm → AI/ML — Clustering
  7pm–9pm → DSA — Arrays
📅 Tuesday
  5pm–7pm → Cloud — Virtualization

➕ 4. Add a Task

Purpose:
Adds a new study task to a specific day.

Command:

python -m plan add <DAY_OF_WEEK> <TIME_SLOT> "<SUBJECT>" "<TOPIC>"


Tip: Always wrap multi-word subjects and topics in quotes " ".

Example:

python -m plan add Wednesday "5pm–7pm" "Cloud Computing" "Virtualization"


Example Output:

✅ Added task for Wednesday: Cloud Computing — Virtualization

❌ 5. Delete a Task

Purpose:
Removes a study task from a given day using its 1-based index.

Command:

python -m plan delete <DAY_OF_WEEK> <TASK_INDEX>


Note:
<TASK_INDEX> corresponds to the number shown next to each task when viewing a day’s schedule (starting from 1).

Example:

python -m plan delete Monday 1


Example Output:

🗑 Removed: AI/ML — Clustering from Monday

✏️ Editing a Task

There is no direct edit command.
To modify an existing task:

Delete the old task using its index:

python -m plan delete <DAY_OF_WEEK> <TASK_INDEX>


Add the new or updated task:

python -m plan add <DAY_OF_WEEK> <TIME_SLOT> "<SUBJECT>" "<TOPIC>"

✅ Quick Summary
Action	Command Example
View today’s tasks	python -m plan today
View a specific day	python -m plan show Monday
View full week	        python -m plan week
Add new task	        python -m plan add Wednesday "5pm–7pm" "AIML" "ML"
Delete task	        python -m plan delete Monday 1