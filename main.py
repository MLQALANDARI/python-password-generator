import secrets
import string
def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(characters)for _ in range(length))
length = int(input("Enter password length: ")
if lenght < 8:
    print("password must be at least 8 characters")
else:
    print("your password:", generate_password(length))
