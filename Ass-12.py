import re

emails = [
    "abc@gmail.com",
    "hello@yahoo.com",
    "wrongmail@",
    "123@test.org"
]

pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

for email in emails:

    if re.match(pattern, email):
        print(email, "Valid")

    else:
        print(email, "Invalid")