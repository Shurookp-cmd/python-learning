task = input("Enter task: ")
file = open("tasks.txt","a")
file.write(task + "\n")
file.close()