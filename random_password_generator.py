import random
import string

def password_generator():
    print("Random Password Generator")
    length = int(input("Enter password length: "))
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))

    print(f"Your generated password is: {password}")

password_generator()
