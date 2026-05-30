name = input("Enter username : ")
password = input("Enter password : ")

if name == "admin" and password == "1234":
    print("Login successful")
else:
    print("Access denied")