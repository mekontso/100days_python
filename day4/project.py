import random

user_choice = int(input("What do you choose ? Type 0 for Rock, 1 for paper and 2 for Scissors \n"))
computer_choice =  random.randint(0,2)

print(f"Computer chose: {computer_choice}" )

if user_choice == computer_choice:
    print("Draw")
elif (user_choice == 0 and computer_choice == 2) or (user_choice == 1 and computer_choice == 0) or (user_choice == 2 and computer_choice == 1):
    print("You Win")
else:
    print("You lose")

