import random

characters = "uoruefsjhjdhfsjdfiorweiorydfsh"
pass_length = int(input("Passwords length : "))

password = " "

for i in range(pass_length):
    password += random.choice(characters)

print(password)