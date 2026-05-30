tasks = []

while True:
    task = input("Enter a task")

    if task == "exit":
        break

    tasks.append(task)
print("Your task : ")

for item in tasks:
    print(item)