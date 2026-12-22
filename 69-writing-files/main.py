import csv
import json
from pathlib import Path

output_dir = Path(__file__).resolve().parent

txt_data = "I like pizza!"
file_path = output_dir / "output.txt"

with file_path.open("w", encoding="utf-8") as file:
    file.write(txt_data)
print(f".txt file '{file_path.name}' has been created successfully")

employee = {"name": "Spongebob", "age": 30, "job": "Cook"}
file_path = output_dir / "output.json"

with file_path.open("w", encoding="utf-8") as file:
    json.dump(employee, file, indent=4)
print(f"JSON file '{file_path.name}' has been created successfully")


employees = [
    ["Name", "Age", "Job"],
    ["Spongebob", 30, "Cook"],
    ["Patrick", 37, "Unemployed"],
    ["Sandy", 27, "Scientist"],
]
file_path = output_dir / "output.csv"

with file_path.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    for row in employees:
        writer.writerow(row)
print(f"CSV file '{file_path.name}' was created")
