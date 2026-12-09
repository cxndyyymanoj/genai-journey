import json

def save_tasks(tasks):
    with open("tasks.json" , "w") as f:
        json.dump(tasks,f)
        
def load_tasks():
    try:
        with open("tasks.json","r") as f:
            return json.load(f)
    except FileNotFoundError:
        return[]
    
tasks=load_tasks()

while True:
    print("\n1. Add task")
    print("2. View tasks")
    print("3. Quit")
    
    choice=input("Choose: ")
    
    if choice == "1":
        new_task = input ("Enter task: ")
        tasks.append(new_task)
        save_tasks(tasks)
        print ("Added !")
    elif choice == "2":
        for i,task in enumerate(tasks, start=1):
            print(i,task)
    elif choice == "3":
        print("See You Later ! ")
        break
    
    else:
        print("Invalid Answer !")