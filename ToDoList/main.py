
from todolist import (
    add_task,
    complete_task,
    delete_task,
    list_tasks,
    save_tasks,
    load_tasks
)


# Load previously saved tasks when the program starts
tasks = load_tasks()


# Main menu loop
while True:

    print("\n========== TO-DO LIST MANAGER ==========")
    print("(A) Add a new task")
    print("(C) Complete a task")
    print("(D) Delete a task")
    print("(L) List all tasks")
    print("(Q) Quit")
    print("========================================")

    choice = input("Choose an option: ").upper()

    # Add a new task
    if choice == "A":

        title = input("Enter task title: ").strip()

        if not title:
            print("Error: Task title cannot be empty.")
            continue

        due_date = input(
            "Enter due date (YYYY-MM-DD) or press Enter to skip: "
        ).strip()

        if not due_date:
            due_date = None

        add_task(tasks, title, due_date)

    # Complete a task
    elif choice == "C":

        list_tasks(tasks)

        try:
            index = int(input("Enter task number to complete: ")) - 1

            if index < 0:
                print("Error: Invalid task number.")
            else:
                complete_task(tasks, index)

        except ValueError:
            print("Error: Please enter a valid number.")

    # Delete a task
    elif choice == "D":

        list_tasks(tasks)

        try:
            index = int(input("Enter task number to delete: ")) - 1

            if index < 0:
                print("Error: Invalid task number.")
            else:
                delete_task(tasks, index)

        except ValueError:
            print("Error: Please enter a valid number.")

    # Display all tasks
    elif choice == "L":

        list_tasks(tasks)

    # Quit the program
    elif choice == "Q":

        save_choice = input(
            "Would you like to save your tasks before quitting? (Y/N): "
        ).upper()

        if save_choice == "Y":
            save_tasks(tasks)

        elif save_choice != "N":
            print("Invalid choice. Returning to the menu.")
            continue

        print("Thank you for using the To-Do List Manager!")
        break

    else:
        print("Invalid option. Please try again.")
