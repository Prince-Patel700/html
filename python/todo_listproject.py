todo_list = []

while True:
    print("\nTo-Do List Menu:")
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        task = input("Enter a task: ")
        todo_list.append(task)
        print("Task added!")
    elif choice == '2':
        if not todo_list:
            print("No tasks in the list.")
        else:
            print("\nTasks:")
            for i, task in enumerate(todo_list):
                print(f"{i+1}. {task}")
    elif choice == '3':
        if not todo_list:
            print("No tasks to remove.")
        else:
            index = int(input("Enter the task number to remove: ")) -1
            if 0 <= index < len(todo_list):
                removed_task = todo_list.pop(index)
                print(f"Removed task: {removed_task}")
            else:
                print("Invalid task number.")
    elif choice == '4':
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")