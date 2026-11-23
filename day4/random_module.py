import random

# random_integer = random.randint(1,10)
# print(random_integer)

# print(random.random()*10)

# if random.randint(1,10) <= 5:
#     print("Heads")
# else:
#     print("Tails")

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]

random_bill_payer = random.randint(0,len(friends)-1)

print("The person who will pay the bill is: "+ friends[random_bill_payer])

print("The person who will pay the bill is: "+ random.choice(friends))
