# 02 - Variables

The examples in `main.py` show how values are stored in variables and used in output and conditions.

## Strings and integers

`first_name`, `last_name`, and `food` store text (`str`), while `age`, `quantity`, and `num_of_students` store integers (`int`). Some variables use type hints, for example `first_name: str`. A type hint describes the expected type of a value, but does not convert the value by itself.

The first `print(first_name)` displays the value of a variable. `email` is another string example and is not used by the other examples.

## Floating-point numbers

`pi`, `price`, `gpa`, and `distance` are floating-point numbers (`float`). The code displays their values with f-strings, such as `f"the price is {price}"`. An expression inside the braces is replaced by its value. The other f-strings combine text with names, food, and numbers.

## Booleans and conditions

`is_student`, `for_sale`, and `is_online` contain `True` or `False` values, which have the `bool` type. Python's `if` and `else` statements use these values to decide which block of code to run. The example prints a corresponding message for each of the three values.

## Further reading

- [Python tutorial: using Python as a calculator](https://docs.python.org/3/tutorial/introduction.html#using-python-as-a-calculator)
- [Python documentation: built-in types](https://docs.python.org/3/library/stdtypes.html)
- [Python tutorial: f-strings and formatting](https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals)
- [Python tutorial: `if` statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
- [Python documentation: typing](https://docs.python.org/3/library/typing.html)