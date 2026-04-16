My_tasks = []

while True:
    print("\n--- To-Do List ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        task = input("Enter task: ")
        My_tasks.append(task)
        print("Task added!")

    elif choice == '2':
        if len(My_tasks) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(My_tasks, start=1):
                print(f"{i}. {task}")

    elif choice == '3':
        print("Exit")
        break

    else:
        print("Invalid choice")
