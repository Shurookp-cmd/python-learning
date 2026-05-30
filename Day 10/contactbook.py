user = {}

user["name"] = input("Enter your name : ")
user["number"] = input("Enter your number : ")

search =  input("Search name : ")

if search in user["name"]:
    print("Phone number is",user["number"])
else:
    print("Contact not found")