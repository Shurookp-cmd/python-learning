while True:
    entry = input("Write diary entry : ")
    if entry == "exit":
        break

    file = open("diary.txt","a")
    file.write(entry + "\n")
    file.close()

file = open("diary.txt","r")
print(file.read())
file.close()