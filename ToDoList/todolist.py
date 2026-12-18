
from datetime import date, datetime
from task import Task
import csv
import os


# Add a new task to the task list
def add_task(task_list, title, due_date=None):

    try:
        # Convert the due date string into a date object
        if due_date:
            due_date = datetime.strptime(
                due_date, "%Y-%m-%d"
            ).date()

        # Create a new Task object
        new_task = Task(title, due_date)

        # Add the task to the list
        task_list.append(new_task)

        print("Task added successfully!")

    except ValueError:
        print("Error: Invalid date format. Use YYYY-MM-DD.")


# Mark a task as completed
def complete_task(task_list, index):

    # Check whether the index is valid
    if index < 0 or index >= len(task_list):
        print("Error: Invalid task number.")
        return

    # Mark the selected task as completed
    task_list[index].completed = True

    print("Task marked as completed!")


# Delete a task from the task list
def delete_task(task_list, index):

    # Check whether the index is valid
    if index < 0 or index >= len(task_list):
        print("Error: Invalid task number.")
        return

    # Remove the selected task
    removed_task = task_list.pop(index)

    print(f"Deleted task: {removed_task.title}")


# Display all tasks
def list_tasks(task_list):

    # Check whether the task list is empty
    if not task_list:
        print("\nYour task list is empty.")
        return

    today = date.today()

    print("\n========== YOUR TASKS ==========")

    # Display each task with its index and information
    for index, task in enumerate(task_list):

        # Determine the task status
        status = "Completed" if task.completed else "Pending"

        # Display the due date
        due = str(task.due_date) if task.due_date else "No due date"

        # Check whether the task is overdue
        overdue = ""

        if task.due_date and task.due_date < today and not task.completed:
            overdue = " [OVERDUE]"

        print(
            f"{index + 1}. [{status}] {task.title} "
            f"| Due: {due}{overdue}"
        )

    print("================================")


# Save tasks to a CSV file
def save_tasks(task_list, filename="tasks.csv"):

    try:
        with open(filename, "w", newline="") as file:

            writer = csv.writer(file)

            # Write CSV column headings
            writer.writerow(["title", "due_date", "completed"])

            # Save each task
            for task in task_list:

                due = task.due_date if task.due_date else ""

                writer.writerow([
                    task.title,
                    due,
                    task.completed
                ])

        print("Tasks saved successfully!")

    except OSError as error:
        print(f"Error saving tasks: {error}")


# Load tasks from a CSV file
def load_tasks(filename="tasks.csv"):

    task_list = []

    # Check whether the file exists
    if not os.path.exists(filename):
        return task_list

    try:
        with open(filename, "r", newline="") as file:

            reader = csv.DictReader(file)

            # Reconstruct each Task object
            for row in reader:

                due = row["due_date"]

                # Convert the due date string into a date object
                if due:
                    due = datetime.strptime(
                        due, "%Y-%m-%d"
                    ).date()

                # Convert completed value into a boolean
                completed = row["completed"].lower() == "true"

                # Create the Task object
                task = Task(
                    row["title"],
                    due,
                    completed
                )

                task_list.append(task)

        print("Tasks loaded successfully!")

    except (OSError, ValueError, KeyError) as error:
        print(f"Error loading tasks: {error}")

    return task_list
