# 11 - Conditional Expressions

This lesson demonstrates Python's conditional expression, often called a ternary expression. Its general form is:

```python
value_if_true if condition else value_if_false
```

Python evaluates the condition and returns one of the two values.

## Examples in `main.py`

- The first `print()` chooses `"positive"` when `num > 0`; otherwise, it chooses `"non-positive"`.
- `result` stores `"EVEN"` or `"ODD"` depending on whether `num` is divisible by 2.
- `max_num` and `min_num` select the larger and smaller values from `a` and `b`.
- `access_level` selects `"Full Access"` for the `"admin"` role and `"Limited Access"` for other roles.
- The final `print()` calls display the selected values.

The variables `age` and `temperature` are currently assigned but not used in the examples.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python language reference: conditional expressions](https://docs.python.org/3/reference/expressions.html#conditional-expressions)
- [Python tutorial: expressions](https://docs.python.org/3/tutorial/introduction.html#first-steps-towards-programming)