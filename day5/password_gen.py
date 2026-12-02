import random
letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['!','#','$','%','&','(',')','*','+']

print("Welcome to the PyPassword Generator!")
number_letters = int(input("How many letters would like in your password? \n"))
number_symbols = int(input("How many symbols would you like? \n"))
number_numbers = int(input("How many numbers would you like? \n"))

size_letters = len(letters)
size_numbers = len(numbers)
size_symbols = len(symbols)
# Easy version
password = ""
for i in range(0, number_letters):
    password = password + (letters[random.randint(0,size_letters-1)])

for i in range(0, number_numbers):
    password = password + (numbers[random.randint(0,size_numbers-1)])

for i in range(0, number_symbols):
    password = password + (symbols[random.randint(0,size_symbols-1)])

print(f"Easy version password: {password}")

# Hard version password
password = ""
password_size  = number_letters + number_symbols + number_numbers
for i in range(0,password_size):
    random_choice = random.randint(1,3)

    if random_choice == 1:
        password = password + (letters[random.randint(0,size_letters-1)])
        continue
    elif random_choice == 2:
        password = password + (numbers[random.randint(0,size_numbers-1)])
        continue
    else:
        password = password + (symbols[random.randint(0,size_symbols-1)])

print(f"Hard version password is {password}")

