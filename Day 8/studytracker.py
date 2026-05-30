que = input("What did you study today? ")
file = open("study.txt","a")
file.write(que + "\n")
file.close()