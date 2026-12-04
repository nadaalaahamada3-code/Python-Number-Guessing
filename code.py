secret_number = 10
limit = 3
print("Welcome to the Guessing Game!")
guess = int(input("Guess A Number 1 to 10: "))
if guess == secret_number:
    print("Well Done! The Number Is Correct")
elif guess < secret_number:
     print("The Number Is Higher. Try Again!")
else:
    print("The Number Is Lower. Try Again!")


secret_number = 10
count = 0
limit = 3
print("Welcome to the Guessing Game!")
while count < limit:
    guess = int(input("Guess A Number 1 to 10: "))
    count += 1

    if guess == secret_number:
       print("Well Done! The Number Is Correct")
       break
    else:
        if count <limit:
           print("Try Again!")
        else:
           print("Game Over!")
