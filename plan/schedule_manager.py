from . import file_handler

def get_schedule_for_day(day):
    """Gets the schedule for a specific day."""
    schedule = file_handler.read_schedule()
    return schedule.get(day, [])

def get_full_week_schedule():
    """Gets the schedule for the entire week."""
    return file_handler.read_schedule()

def add_task(day, time, subject, topic):
    """Adds a new task to the schedule."""
    schedule = file_handler.read_schedule()
    if day not in schedule:
        schedule[day] = []
    schedule[day].append({"time": time, "subject": subject, "topic": topic})
    file_handler.write_schedule(schedule)
    return f"✅ Added task for {day}: {subject} — {topic}"

def delete_task(day, task_index):
    """Deletes a task from the schedule by its index."""
    schedule = file_handler.read_schedule()
    if day in schedule and 0 <= task_index < len(schedule[day]):
        removed_task = schedule[day].pop(task_index)
        file_handler.write_schedule(schedule)
        return f"🗑 Removed: {removed_task['subject']} — {removed_task['topic']} from {day}"
    return f"❌ Invalid task index for {day}."

def format_day_schedule(day, tasks):
    """Formats the schedule for a single day."""
    if not tasks:
        return f"📅 {day}'s Study Plan\n───────────────────────────\nNo tasks scheduled for this day.\n───────────────────────────"
    
    formatted_tasks = [f"{idx + 1}. {task['time']} → {task['subject']} — {task['topic']}" for idx, task in enumerate(tasks)]
    return f"📅 {day}'s Study Plan\n───────────────────────────\n" + "\n".join(formatted_tasks) + "\n───────────────────────────"

def format_full_week(schedule):
    """Formats the schedule for the entire week."""
    if not any(schedule.values()):
        return "No tasks scheduled for the week."

    output = []
    for day, tasks in schedule.items():
        if tasks:
            output.append(f"📅 {day}")
            for task in tasks:
                output.append(f"  {task['time']} → {task['subject']} — {task['topic']}")
    return "\n".join(output)
