try:
    balance = 0

    while True:
        deposit = input("Enter deposit : ")

        if deposit == "exit":
            break

        deposit = int(deposit)
        withdraw = int(input("Enter withdraw : "))

        balance = balance + deposit - withdraw

        print("Balance : ",balance)

except ValueError:
    print("Number only")