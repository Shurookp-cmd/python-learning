try:
    mark1 = int(input("Enter a mark : "))
    mark2 = int(input("Enter a mark : "))
    mark3 = int(input("Enter a mark : "))

    avg = mark1 + mark2 + mark3 / 3

    print("Average mark is",avg)

except:
    print("Error")