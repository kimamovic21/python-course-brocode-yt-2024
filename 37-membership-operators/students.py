students = ["John", "Mary", "Bob", "Mosh", "Sarah"]

student = input("Enter the name of a student: ")

if student in students:
    print(f"{student} is a student")

if student not in students:
    print(f"{student} is not a student")
