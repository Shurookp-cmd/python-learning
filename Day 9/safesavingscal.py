try:
    current = int(input("Enter current salary : "))
    monthly = int(input("Enter monthly salary : "))

    savings = current + monthly*12

    print("Total savings : ",savings)

except:
    print("Error")