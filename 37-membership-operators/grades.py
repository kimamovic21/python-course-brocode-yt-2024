grades = {
    "Sandy": "A",
    "Mandy": "B",
    "Teddy": "C",
    "Maddy": "D",
    "Randy": "E",
    "Patty": "F",
}

student = input("Enter the name of the student: ")

if student in grades:
    print(f"{student}'s grade is {grades[student]}")
else:
    print(f"{student} not found")
