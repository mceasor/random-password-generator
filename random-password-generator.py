# Random Password Generator Project

import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password? "))
nr_symbols = int(input("How many symbols would you like? "))
nr_numbers = int(input("How many numbers would you like? "))

rand_list = [letters, numbers, symbols]
total_chars = nr_numbers + nr_letters + nr_symbols
password = ''
num_letters, num_numbers, num_symbols, i = 0, 0, 0, 0

while i < total_chars:
    rand_type = random.choice(rand_list)
    rand_char = random.choice(rand_type)

    if rand_char in letters and num_letters < nr_letters:
        num_letters += 1
        password += rand_char
        i += 1
    elif rand_char in numbers and num_numbers < nr_numbers:
        num_numbers += 1
        password += rand_char
        i += 1
    elif rand_char in symbols and num_symbols < nr_symbols:
        num_symbols += 1
        password += rand_char
        i += 1

print(password)