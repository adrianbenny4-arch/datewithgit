from utils.logger import log
tasks = []
def add_task(title):
    task = {
        "title": title,
        "completed": False 
    }
    tasks.append(task)
    log("task added successfully")

def view_task():
    if not tasks:
        print("no tasks avalable.")
        return 
    for i in range(len(tasks)):
        print(tasks)
        if tasks[i]["completed"] == True:
            status = "completed"
        else:
            status = "pending"
        print ("\nyour tasks:",tasks[i]["title"])
def complete_task(n):
    if n > 0 and n <=len(tasks):
        tasks[n-1]["completed"]=True
        print("task is completed")
    log("task marked as completed")
def delete_tasks(num):
    if not tasks:
        print("task not available.")
        return
    tasks.pop(num)
    log("task deleted successfully")
    print("deleted successfully.")   