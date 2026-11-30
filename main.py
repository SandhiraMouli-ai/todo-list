tasks = []

def show_tasks():
    if not tasks:
        print("No tasks yet.")
    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task}")

while True:
    print("\n1. Add task  2. View tasks  3. Remove task  4. Exit")
    choice = input("Choose: ")
    if choice == "1":
        task = input("Task: ").strip()
        if task: tasks.append(task)
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        show_tasks()
        try:
            index = int(input("Task number to remove: ")) - 1
            print("Removed:", tasks.pop(index))
        except (ValueError, IndexError):
            print("Invalid task number.")
    elif choice == "4":
        break
    else:
        print("Choose 1, 2, 3 or 4.")
