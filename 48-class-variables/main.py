class Student:

    class_year = "2025"
    number_of_students = 0

    def __init__(self, name, age):
        self.name = name
        self.age = age

        Student.number_of_students += 1


Student1 = Student("SpongeBob", 15)
Student2 = Student("Patrick", 16)
Student3 = Student("Squidward", 17)
Student4 = Student("Sandy", 16)

print(f"{Student1.name} is in the class of {Student1.class_year}.")
print(f"{Student2.name} is in the class of {Student2.class_year}.")
print(f"{Student3.name} is in the class of {Student3.class_year}.")
print(f"{Student4.name} is in the class of {Student4.class_year}.")

print(f"Total number of students: {Student.number_of_students}")
