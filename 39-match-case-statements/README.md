# 39 - Match-Case Statements

The `match` statement compares a value against patterns in a sequence of `case` blocks. Python checks the cases from top to bottom and runs the first matching block. The `match`/`case` syntax was introduced in Python 3.10.

## `main.py`: checking whether a day is on the weekend

- `is_weekend(day)` uses `match` to compare a day name against several string patterns.
- The `|` operator combines alternatives, so either `"Saturday"` or `"Sunday"` returns `True`.
- The weekday case groups Monday through Friday and returns `False`.
- `case _` is a wildcard pattern that matches any value not handled by earlier cases. Here it returns `False` for an unrecognized day.
- The function expects day names with the same capitalization as its patterns. The calls demonstrate a weekday, a weekend day, and an unrecognized value.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python tutorial: `match` statements](https://docs.python.org/3/tutorial/controlflow.html#match-statements)
- [PEP 634: Structural Pattern Matching](https://peps.python.org/pep-0634/)
- [PEP 636: Structural Pattern Matching tutorial](https://peps.python.org/pep-0636/)
