import csv
import json
from pathlib import Path

source_dir = Path(__file__).resolve().parent.parent / "69-writing-files"

file_path = source_dir / "output.txt"
try:
    with file_path.open("r", encoding="utf-8") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("That file was not found")
except PermissionError:
    print("You do not have permission to read that file")

file_path = source_dir / "output.json"
try:
     with file_path.open("r", encoding="utf-8") as file:
        content = json.load(file)
        print(content)
except FileNotFoundError:
    print("That file was not found")
except PermissionError:
    print("You do not have permission to read that file")

file_path = source_dir / "output.csv"
try:
    with file_path.open("r", newline="", encoding="utf-8") as file:
        content = csv.reader(file)
        for line in content:
            print(line)
except FileNotFoundError:
    print("That file was not found")
except PermissionError:
    print("You do not have permission to read that file")
