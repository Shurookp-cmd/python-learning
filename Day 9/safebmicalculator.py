try:
    weight = float(input("Enter a weight : "))
    height = float(input("Enter a height : "))

    bmi = weight / height**2

    print("BMi is ",bmi)

except:
    print("Invalid input")