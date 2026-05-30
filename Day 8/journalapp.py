entry = input("Write journal entry : ")
file = open("journal.txt","a")
file.write(entry + "\n")
file.close()

print("Journal saved!")