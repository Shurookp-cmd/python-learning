goal = input("Enter your dream life goal : ")
file =  open("dream.txt","a")
file.write(goal + "\n")
file.close()

print("goal saved!")