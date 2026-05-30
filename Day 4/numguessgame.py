secret = 15
 
while True:
    guess = int(input("Guess a number : "))

    if guess == secret:
        print("Correct!")
        break
    else:
        print("Try again")