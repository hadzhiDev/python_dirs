from datetime import datetime, timedelta, timezone
import json

file = open('/Users/Khozhiakbar/Downloads/Projects/Back-End/Python/15_datetime/to_do/toDo.json', 'r+')
data = file.read()
file_data = json.loads(data)

now = datetime.now()

def addNewTask(task_name, task_deadline) :
    new_task = {
        'name': task_name,
        'time': task_deadline
    }
    file_data["emp_details"].append(new_task)
    file.seek(0)
    json.dump(file_data, file, indent = 4)
    print(file_data["emp_details"])

def taskSDeadline(which_one_func) :
    for item in file_data["emp_details"] :
        idx = file_data["emp_details"].index(item)
        if int(which_one_func) - 1 == idx :
            rest = item['time'].split(' ')
            planned_date = datetime(int(rest[0]), int(rest[1]), int(rest[2]))
            print(f"{idx + 1}) {item['name']} is should be done in {planned_date - now}")

def listOfTasks() :
    temp = '\n'
    for item in file_data["emp_details"] :
        idx = file_data["emp_details"].index(item)
        temp += f"""{idx + 1}) {item['name']} \n"""
    which_one = int(input(f"Which task's info do you want to see? {temp}"))
    taskSDeadline(which_one)

while True :
    option = int(input("""Welcome to our toDo_list system!)
Choose option: 
1) Add a new task
2) See the list of tasks
"""))
    if option == 1 :
        task = input('Write the task: ')
        time_input = input('Enter the date yyyy mm dd: ')
        addNewTask(task, time_input)
        continue
    elif option == 2 :
        listOfTasks()
        continue
    else:
        break