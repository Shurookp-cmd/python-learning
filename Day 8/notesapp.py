note = input("Enter note : ")
file = open("notes.txt","a")
file.write(note + "\n")
file.close()

print("Note Saved!")