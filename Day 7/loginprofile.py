user = {
    "username" : "shurook",
    "password" : "1234"

}

username = input("Enter the username")
password = input("Enter the password")

if username == user["username"] and password == user["password"]:
    print("Login successful")
else:
    print("username and password is wrong")