name = input("Enter your name: ")
print("Hello, " + name + "!")
length = len(name)
print("Your name has " + str(length) + " characters.")

result = name.upper()
print("Your name in uppercase: " + result)

result = name.lower()
print("Your name in lowercase: " + result)

result = name.title()
print("Your name in titlecase: " + result)

find_p = name.find("P")
print("The position of the letter 'P': " + str(find_p))

name = name.capitalize()

is_digit = name.isdigit()
is_numeric = name.isnumeric()
print("Is your name made of digits? " + str(is_digit))
print("Is your name numeric? " + str(is_numeric))

phone_number = input("What is your phone number? ")
phone_number = phone_number.replace("-", "")
print("Phone without dashes: " + phone_number)
