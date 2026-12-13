tasks=[]
while True:
    print("\n ----to-do list----")
    print("1:show tasks")
    print("2:add task")
    print("3:mark task as done")
    print("4:delete task")
    print("5:exit")
    choice= input("enter your choice (1-5):")

    if choice=="1":
        if len(tasks)==0:
            print("No task yet")
        else:
            for number,item in enumerate(tasks,start=1):
                if item["done"] == True:
                    status="done"
                else:
                    status="Not done"
                print(str(number)+ "."+ item["task"] + "["+status+"]")

    elif choice=="2":
        new_task=input("enter the task:")
        tasks.append({"task":new_task,"done":False})
        print("task added!")

    elif choice=="3":
        if len(tasks)==0:
            print("no tasks to update status.")
        else:
            for number,item in enumerate (tasks,start=1):
                print(str(number)+"."+ item["task"])
                task_num=int(input("which no task is done?"))
            if 1<=task_num<=len(tasks):
                tasks[task_num-1]["done"]=True
                print("marked as done!")
            else:
                print("invalid number!")

    elif choice=="4":
        if len(tasks)==0:
            print("No task to delete.")
        else:
            for number,item in enumerate(tasks,start=1):
                print(str(number)+"."+item["task"])
                task_num=int(input("which task to delete? (1-4):"))
                if 1<=task_num<=len(tasks):
                    tasks.pop(task_num-1)
                    print("task deleted")
                else:
                    print("invalid number!")

    elif choice=="5":
        print("bye!")
        break
    else:
        print("please enter valid number!")
    
