# Mini Project 2: To-Do List App
# Objective: Manage and save daily tasks

def show_menu():
    print("\nTo-Do List Menu:")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

file_name = "tasks.txt"

while True:
    show_menu()
    choice = input("Enter choice: ")

    if choice == "1":
        try:
            with open(file_name, "r") as f:
                tasks = f.readlines()
                if tasks:
                    print("\nYour Tasks:")
                    for i, task in enumerate(tasks, 1):
                        print(f"{i}. {task.strip()}")
                else:
                    print("No tasks found.")
        except FileNotFoundError:
            print("No tasks found.")
    elif choice == "2":
        task = input("Enter new task: ")
        with open(file_name, "a") as f:
            f.write(task + "\n")
        print("Task added.")
    elif choice == "3":
        with open(file_name, "r") as f:
            tasks = f.readlines()
        task_num = int(input("Enter task number to remove: "))
        if 0 < task_num <= len(tasks):
            tasks.pop(task_num - 1)
            with open(file_name, "w") as f:
                f.writelines(tasks)
            print("Task removed.")
        else:
            print("Invalid number.")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
