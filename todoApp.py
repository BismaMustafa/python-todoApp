todo_list = []

def add_task():
    task = input("Enter the task you want to add: ")
    todo_list.append({"task": task, "status": "pending"})
    print(f'Task "{task}" added successfully.\n')

def view_tasks():
    print("\nYour TODO list:")
    if len(todo_list) == 0:
        print("No tasks available.\n")
    else:
        for index, task in enumerate(todo_list, 1):
            print(f"{index}. {task['task']} - {task['status']}")
    print()

def remove_task():
    if len(todo_list) == 0:
        print("List is empty.\n")
    else:
        try:
            search_index = int(input("Enter the task number that you want to remove: "))
            if 1 <= search_index <= len(todo_list):
                removed_task = todo_list.pop(search_index - 1)
                print(f"Task removed: {removed_task['task']}\n")
            else:
                print("Invalid task number.\n")
        except ValueError:
            print("Please enter a valid task number.\n")

def mark_done():
    if len(todo_list) == 0:
        print("List is empty.\n")
    else:
        try:
            search_index = int(input("Enter the task number that you want to mark as complete: "))
            if 1 <= search_index <= len(todo_list):
                todo_list[search_index - 1]["status"] = "done"
                print(f"Task '{todo_list[search_index - 1]['task']}' has been marked as completed.\n")
            else:
                print("Invalid task number.\n")
        except ValueError:
            print("Please enter a valid task number.\n")

def menu():
    while True:
        print("========== TODO APP ==========")
        print("1. Add a New Task")
        print("2. View All Tasks")
        print("3. Remove a Task")
        print("4. Mark Task as Completed")
        print("5. Exit")
        print("==============================")
        
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            remove_task()
        elif choice == "4":
            mark_done()
        elif choice == "5":
            print("Exiting the application. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")

# Run the app
menu()


            
    
            
        
        
        