# 48 - Class Variables

Class variables are defined in the class body and shared by all instances. Instance variables are set on `self` and hold data specific to each object.

## `main.py`: class and instance variables

- `Student.class_year` is a class variable shared by every student.
- `Student.number_of_students` is a class variable used to count created instances.
- `__init__()` sets `name` and `age` as instance variables, then increments the shared counter through `Student.number_of_students`.
- The program creates four students. Each instance has its own name and age, while all four access the same class year.
- The final output shows the names and shared class year, followed by the total student count.

The class name is used to update the shared counter explicitly, making clear that the value belongs to the class rather than to one student instance.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python tutorial: class and instance variables](https://docs.python.org/3/tutorial/classes.html#class-and-instance-variables)
- [Python tutorial: classes](https://docs.python.org/3/tutorial/classes.html)
- [Python glossary: class and instance](https://docs.python.org/3/glossary.html)