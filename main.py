import random
import string

length = int(input("Enter the length of the password: "))
digits = input("want to include digits? (y/n):").lower() == 'y'
symbols = input("want to include symbols? (y/n):").lower() == 'y'

chars = string.ascii_letters
if digits:
    chars += string.digits
if symbols:
    chars += string.punctuation

password ="".join(random.choice(chars) for _ in range(length))
print("Generated password:", password)