try:
    price = int(input("Enter a price : "))
    quantity = int(input("Enter a quantity : "))

    bill = price * quantity

    print("Total bill is ",bill)

except:
    print("Invaild input")