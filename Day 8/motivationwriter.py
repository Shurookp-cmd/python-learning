quote = input("Enter a quote : ")
file = open("quote.txt","a")
file.write(quote + " \n")
file.close()

print("quote saved!")