grades = ["80", "95", "67", "58", "77", "63"]

passing_grades = [grade for grade in grades if int(grade) >= 60]

print(passing_grades)
