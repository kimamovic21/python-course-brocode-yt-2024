# 57 - Nested Classes

A nested class is defined inside another class. It can group a helper type with the class that uses it. In this example, `Employee` is defined inside `Company` and is used to create employee objects for each company.

## `main.py`: companies and their employees

- `Company.Employee` is a nested class with `name`, `position`, and a `get_details()` method.
- Each `Company` object stores its own company name and an employee list.
- `add_employee()` creates an employee through `self.Employee(...)` and adds it to that company's list.
- `list_employees()` returns the details of that company's employees.
- The program creates two companies with separate employee lists and prints the employees of `company2` (`Chum Bucket`).

The employee objects are created by the nested class, but each company instance maintains its own collection.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The terminal prints the Chum Bucket employees and their positions.

## Further reading

- [Python tutorial: nested class definitions](https://docs.python.org/3/tutorial/classes.html)
- [Python tutorial: classes](https://docs.python.org/3/tutorial/classes.html)
- [Python glossary: nested scope](https://docs.python.org/3/glossary.html#term-nested-scope)