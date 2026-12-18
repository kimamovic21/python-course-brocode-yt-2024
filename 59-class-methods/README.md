# 59 - Class Methods

A class method receives the class itself as its first argument, conventionally named `cls`. It is marked with `@classmethod` and is useful for working with class-level data shared by all instances.

## `main.py`: counting students and averaging GPA

- `Student.count` and `Student.total_gpa` are class variables shared by every student.
- `__init__()` stores each student's `name` and `gpa`, then updates the shared count and GPA total.
- `get_info()` is an instance method because it uses data from a particular student.
- `get_count()` is a class method that reads the shared student count through `cls`.
- `get_average_gpa()` calculates the average from the shared total and count, returning `0` if there are no students.
- The program creates three students and prints the total count and average GPA.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The terminal prints the student count and average GPA.

## Further reading

- [Python documentation: class methods](https://docs.python.org/3/library/functions.html#classmethod)
- [Python tutorial: class and instance variables](https://docs.python.org/3/tutorial/classes.html#class-and-instance-variables)
- [Python tutorial: classes](https://docs.python.org/3/tutorial/classes.html)