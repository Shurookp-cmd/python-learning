user = {}

user["name"] = input("Enter your name : ")
user["style"] = input("Art style : ")
user["color"] = input("Favorite color : ")
user["country"] = input("Dream gallery country : ")

print("Artist profile")

for key in user:
    print(key,":",user[key])