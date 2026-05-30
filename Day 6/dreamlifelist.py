dream_life = []

while True:
    car = input("Enter your dream car : ")
    

    if car == "exit":
        break

    house = input("Enter you dream house : ")
    job = input("Enter your dream job : ")
    country = input("Enter your dream country : ")

    dream_life.append(car)
    dream_life.append(house)
    dream_life.append(job)
    dream_life.append(country)

print("My dream life goals : ")

for item in dream_life:
    print(item)