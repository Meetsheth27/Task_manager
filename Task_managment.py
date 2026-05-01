def show_tasks():
    try:
        with open("tasks.txt", "r") as f:
            tasks = f.readlines()
            if not tasks:
                print("No tasks yet!")
            else:
                print("\nYour Tasks:")
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task.strip()}")
    except FileNotFoundError:
        print("No tasks file found.")

def add_task():
    task = input("Enter new task: ")
    with open("tasks.txt", "a") as f:
        f.write(task + "\n")
    print("Task added!")

def delete_task():
    show_tasks()
    try:
        num = int(input("Enter task number to delete: "))
        with open("tasks.txt", "r") as f:
            tasks = f.readlines()

        tasks.pop(num - 1)

        with open("tasks.txt", "w") as f:
            f.writelines(tasks)

        print("Task deleted!")
    except:
        print("Invalid input!")

while True:
    print("\n1. Show Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        show_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        break
    else:
        print("Invalid choice!")