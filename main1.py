import secrets
import string

length = int(input("Enter password length: "))

characters = (
    string.ascii_letters +
    string.digits +
    string.punctuation
)

if length < 12:
    print("Please enter at least 12 characters.")
else:
    password = "".join(
        secrets.choice(characters)
        for i in range(length)
    )

    print("Generated Password:", password)