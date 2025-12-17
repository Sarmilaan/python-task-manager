def task():
    tasks = []
    print("-----------WELCOME------------")

    total_task = int(input("Enter number of tasks to enter = "))
    for i in range(1 , total_task+1):
        task_name = input(f"Enter task {i} = ")
        tasks.append(task_name)

    print(f"Today's tasks are ....{tasks}")
    while True:
        operation = int(input(f"Enter 1-Add, 2-Update, 3-Delete, 4-View, 5-Stop/Exit = "))
        if operation==1:
            add = input("Enter task you want to add = ")
            tasks.append(add)
            print(f"Task {add} has beeen sucessfully added .......")

        elif operation==2:
            update_value= input("Enter the task name you want to update = ")
            if update_value in tasks:
                up = input("Enter new task =")
                ind = tasks.index(update_value)
                tasks[ind] = up
                print(f"Updated task {up} is been added .....")
            else:
                print("Invalid Input")

        elif operation==3:
            del_val= input("Which task you want to delete = ")
            if del_val in tasks:
                ind = tasks.index(del_val)
                del tasks[ind]
                print(f"Task {del_val} has been deleted.....")
            else:
                print("Invalid Input")

        elif operation==4:
            print(f"Total tasks = {tasks}")

        elif operation==5:
            print("Closing the program....")
            break

        else:
            print("Invalid Input")
task()