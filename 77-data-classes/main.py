from pathlib import Path


def count_to(n):
    count = 1
    while count <= n:
        yield count
        count += 1


number = int(input("Enter a number to count up to: "))

for n in count_to(number):
    print(n)


def read_file(file_path):
    with open(file_path, encoding="utf-8") as file:
        for line in file:
            yield line.strip()


filepath = Path(__file__).resolve().parent / "test.txt"

for line in read_file(filepath):
    print(line)
