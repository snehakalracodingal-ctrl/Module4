import random

# define characters
lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"

# combine all characters
all_chars = lower + upper + numbers

# password length
length = int(input("Enter password length: "))

# create password as list
password = random.sample(all_chars, length)

# shuffle the password
random.shuffle(password)

# join list into string
final_password = "".join(password)

print("Generated Password:", final_password)


import random
import string

# length of password
length = 10

# characters to use
lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
digits = string.digits

# combine all characters
all_chars = lowercase + uppercase + digits

# generate password
password = random.sample(all_chars, length)

# shuffle password
random.shuffle(password)

# convert list to string
final_password = "".join(password)

print("Generated Password:", final_password)
