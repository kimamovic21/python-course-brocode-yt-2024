# 06 - If Statements

This lesson demonstrates how conditional statements choose which code to run. The folder contains five short examples; open and run each `.py` file individually.

## `main.py`: age eligibility

The program asks for an age and converts the input to an integer. It checks the conditions from top to bottom:

- Ages of 100 or more print the upper-age message.
- Ages of zero or less print that the person is not born yet.
- An age of exactly 17 prints that the person can sign up next year.
- Other ages of 18 or more print the signup message.
- Any remaining age prints the message for a minor.

An `if` condition is checked first, `elif` conditions are checked only if previous conditions were false, and `else` handles the remaining cases. Enter a whole number when prompted.

## Other examples

- `response.py` reads a response and uses `if`/`elif`/`else` to handle the uppercase answers `Y`, `N`, or anything else.
- `online.py` checks a Boolean value set to `True` and prints whether the user is online.
- `name.py` checks whether the entered name is an empty string; it prints a missing-name message or greets the user.
- `bool.py` checks a Boolean value set to `False` and prints whether an item is for sale.

## Comparison operators

The age example uses `>=`, `<=`, and `==` to compare values. Python also supports `!=`, `>`, and `<` for not equal, greater than, and less than.

## Further reading

- [Python tutorial: `if` statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
- [Python documentation: comparisons](https://docs.python.org/3/library/stdtypes.html#comparisons)
- [Python documentation: Boolean type](https://docs.python.org/3/library/stdtypes.html#boolean-type)