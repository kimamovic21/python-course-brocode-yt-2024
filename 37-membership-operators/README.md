# 37 - Membership Operators

Membership operators check whether a value is present in a sequence or collection. Python's `in` operator is true when a match is found, while `not in` is true when no match is found. They work with strings, lists, tuples, sets, and dictionary keys.

## `main.py`: checking a tuple

- `colors` is a tuple of color names.
- The `in` condition checks whether `"green"` is present.
- The `not in` condition checks whether `"yellow"` is absent.

## `word.py`: searching a string

- The program checks whether the user's input occurs in `"APPLE"`.
- String membership checks for a substring, and the comparison is case-sensitive. For example, `"A"` is found but `"a"` is not.

## `email.py`: checking characters in a string

- The program checks whether the email string contains both `"@"` and `"."`.
- This is a simple demonstration of string membership, not complete email-address validation.

## `grades.py`: checking dictionary keys

- `grades` maps student names to letter grades.
- `student in grades` checks whether the entered name is a dictionary key.
- When found, the program uses that key to display the corresponding grade.

## `students.py`: checking list membership

- `students` is a list of names.
- The program uses `in` to report whether the entered name is in the list.
- A second `not in` condition reports when the name is absent.

## Run an example

Open any Python file in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. You can also use the **Run Python File** button in the editor. Examples that call `input()` wait for a response in the integrated terminal.

## Further reading

- [Python tutorial: membership tests](https://docs.python.org/3/reference/expressions.html#membership-test-operations)
- [Python documentation: comparison operators](https://docs.python.org/3/library/stdtypes.html#comparisons)
- [Python documentation: dictionary views and keys](https://docs.python.org/3/library/stdtypes.html#dict)
