
from datetime import date


class Task:
    # Initialize a new task
    def __init__(self, title, due_date=None, completed=False):
        self.title = title
        self.due_date = due_date
        self.completed = completed

    # Return a formatted string representation of the task
    def __str__(self):
        # Display X if completed, otherwise display -
        status = "X" if self.completed else "-"

        # Format the due date
        if self.due_date:
            return f"[{status}] {self.title} (due {self.due_date})"

        return f"[{status}] {self.title}"
