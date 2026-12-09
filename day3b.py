import json

def save_tasks(tasks):
    with open("tasks.json", "w") as f:
        json.dump(tasks, f)

def load_tasks():
    try:
        with open("tasks.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

#save_tasks(["buy milk", "study python"])
#print("saved!")

result = load_tasks()
print(result)