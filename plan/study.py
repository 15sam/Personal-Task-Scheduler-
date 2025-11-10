
import argparse
import datetime
from . import schedule_manager

def main():
    parser = argparse.ArgumentParser(description="A simple command-line study scheduler.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Command to view today's schedule
    subparsers.add_parser("today", help="View today's study schedule.")

    # Command to view a specific day's schedule
    show_parser = subparsers.add_parser("show", help="View a specific day's study schedule.")
    show_parser.add_argument("day", help="The day to show the schedule for (e.g., Monday).")

    # Command to view the full week's schedule
    subparsers.add_parser("week", help="View the full week's study schedule.")

    # Command to add a task
    add_parser = subparsers.add_parser("add", help="Add a new task to the schedule.")
    add_parser.add_argument("day", help="The day to add the task to.")
    add_parser.add_argument("time", help="The time slot for the task (e.g., 6pm-8pm).")
    add_parser.add_argument("subject", help="The subject of the task.")
    add_parser.add_argument("topic", help="The topic of the task.")

    # Command to delete a task
    delete_parser = subparsers.add_parser("delete", help="Delete a task from the schedule.")
    delete_parser.add_argument("day", help="The day to delete the task from.")
    delete_parser.add_argument("index", type=int, help="The index of the task to delete (starting from 1).")

    args = parser.parse_args()

    if args.command == "today":
        today = datetime.datetime.today().strftime("%A")
        tasks = schedule_manager.get_schedule_for_day(today)
        print(schedule_manager.format_day_schedule(today, tasks))

    elif args.command == "show":
        tasks = schedule_manager.get_schedule_for_day(args.day)
        print(schedule_manager.format_day_schedule(args.day, tasks))

    elif args.command == "week":
        schedule = schedule_manager.get_full_week_schedule()
        print(schedule_manager.format_full_week(schedule))

    elif args.command == "add":
        message = schedule_manager.add_task(args.day, args.time, args.subject, args.topic)
        print(message)

    elif args.command == "delete":
        message = schedule_manager.delete_task(args.day, args.index - 1)
        print(message)

if __name__ == "__main__":
    main()
