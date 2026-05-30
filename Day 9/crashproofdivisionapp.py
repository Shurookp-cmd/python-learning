try:
    num1 = int(input("Enter a number : "))
    num2 = int(input("Enter a number : "))

    print("Answer :",num1 / num2)

except ValueError:
    print("Please enter numbers only")

except ZeroDivisionError:
    print("Cannot divide by zero")