from pathlib import Path

number = int(input("Enter a number to count up to: "))

counter = (count for count in range(1, number + 1))

for n in counter:
    print(n)

file_path = Path(__file__).resolve().parent / "test.txt"

with open(file_path, encoding="utf-8") as file:
    lines = (line.strip() for line in file)
    for line in lines:
        print(line)


number = int(input("Enter a number to square up to: "))

even_squares = (x**2 for x in range(1, number + 1) if x % 2 == 0)

for square in even_squares:
    print(square)
