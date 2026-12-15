# 38 - List Comprehensions

List comprehensions create a new list by evaluating an expression for each item in an iterable. An optional `if` clause filters which items are included. A conditional expression can also choose between two values for each item.

The common forms used in this lesson are:

- `[expression for item in iterable]`
- `[expression for item in iterable if condition]`
- `[value_if_true if condition else value_if_false for item in iterable]`

## `main.py`: transforming and selecting values

- The first four comprehensions create multiples of 2, 3, 4, and 5 from the numbers 1 through 10.
- `evens` uses an `if` filter to keep only even numbers from 1 through 20.
- `labels` uses an `if`-`else` conditional expression to label each number from 1 through 10 as `"even"` or `"odd"`.
- The `print()` calls display each resulting list.

## `fruits.py`: extracting the first character

- `fruit_chars` creates a list containing the first character of each fruit name.
- The comprehension preserves the order of the original fruit list.

## `grades.py`: filtering passing grades

- The grade values are stored as strings.
- The comprehension converts each grade to an integer for comparison and keeps grades of 60 or higher.
- The resulting list contains the original grade strings, not the converted integers.

## `numbers.py`: filtering by sign and parity

- `positive_nums` and `negative_nums` select values greater than and less than zero.
- `even_nums` keeps values divisible by 2.
- `odd_nums` keeps values that are not divisible by 2, including negative odd values.

## Run an example

Open any Python file in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python tutorial: list comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)
- [Python tutorial: nested list comprehensions](https://docs.python.org/3/tutorial/datastructures.html#nested-list-comprehensions)
- [Python documentation: conditional expressions](https://docs.python.org/3/reference/expressions.html#conditional-expressions)