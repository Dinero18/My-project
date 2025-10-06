import random

# Lists of possible characters
letters = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
numbers = list("0123456789")
symbols = list("!#$%&()*+,-./:;<=>?@[]^_{|}~")

# Asking user for input
nr_letters = int(input("How many letters would you like in your password? "))
nr_numbers = int(input("How many numbers would you like? "))
nr_symbols = int(input("How many symbols would you like? "))

# Building password list
password_list = []

# Add random letters
for _ in range(nr_letters):
    password_list.append(random.choice(letters))

# Add random numbers
for _ in range(nr_numbers):
    password_list.append(random.choice(numbers))

# Add random symbols
for _ in range(nr_symbols):
    password_list.append(random.choice(symbols))

# Shuffle the list to mix everything
random.shuffle(password_list)

# Join the list into a string
password = "".join(password_list)

print(f"Your random password is: {password}")