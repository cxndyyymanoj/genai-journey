import json

def save_tasks(tasks):
    with open("tasks.json", "w") as f:
        json.dump(tasks, f)

def load_tasks():
    try:
        with open("tasks.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print("No existing tasks found.")
        return []

tasks = load_tasks()

while True:
    print("\n1. Add task")
    print("2. View tasks")
    print("3. Quit")
    print("4. Remove task")

    choice = input("Choose: ")

    if choice == "1":
        new_task = input("Enter task: ")
        tasks.append(new_task)
        save_tasks(tasks)
        print("Added !")
    elif choice == "2":
        for i, task in enumerate(tasks, start=1):
            print(i, task)
    elif choice == "3":
        print("See You Later !")
        break
    elif choice == "4":
        try:
            task_number = int(input("Which number to delete? "))
            if 1 <= task_number <= len(tasks):
                removed_task = tasks.pop(task_number - 1)
                save_tasks(tasks)
                print(f"Removed: {removed_task}")
            else:
                print("Invalid task number!")
        except ValueError:
            print("Please Type A Number !")
    else:
        print("Invalid Answer !")