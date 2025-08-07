import random
import string

def generate_password():
    length = int(input('Password length:'))

    include_upper = input('Do you want to include uppercase letters? (Yes/No):').lower() == 'yes'
    include_lower = input('Do you want to include lowercase letters? (Yes/No):').lower() == 'yes'
    include_digits = input('Do you want to include numbers? (Yes/No):').lower() == 'yes'
    include_symbols = input('Do you want to include symbols? (Yes/No):').lower() == 'yes'

    characters = ''

    if include_upper: characters += string.ascii_uppercase
    if include_lower: characters += string.ascii_lowercase
    if include_digits: characters += string.digits
    if include_symbols: characters += string.punctuation

    if not characters:
        print('You need to pick at least one character type.')
        return

    password = ''
    for _ in range(length):
        password += random.choice(characters)

    print('Your generated password:', password)

generate_password()