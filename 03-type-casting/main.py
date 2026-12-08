name: str = "Bro"
age: int = 25
is_student: bool = False
gpa: float = 3.5

print(type(name))
print(type(age))
print(type(is_student))
print(type(gpa))

age = float(age)
print(age)

print(int(gpa))

age_text = "25"
age_from_text = int(age_text)
print(age_from_text)

price_text = "19.99"
price_from_text = float(price_text)
print(price_from_text)

message = "I am " + str(age_from_text) + " years old"
print(message)
