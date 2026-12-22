# 74 - Iterators

An iterator produces values one at a time. Python's iterator protocol uses `__iter__()` to obtain an iterator and `__next__()` to obtain its next value. When there are no more values, `__next__()` raises `StopIteration`.

## `main.py`: rolling dice

- `Dice(3)` creates an iterator configured to produce three rolls. The `rolls` attribute stores the limit and `count` tracks how many values have been produced.
- `__iter__()` returns `self`, so the `Dice` object is its own iterator.
- Each call to `__next__()` increments `count` and returns a random integer from 1 through 6 while the limit has not been reached.
- Once all rolls are used, `__next__()` raises `StopIteration`. The `for` loop handles this exception and ends normally.
- The loop prints three rolls. Their values may differ each time the program runs. Once exhausted, the same iterator will not produce more values; create another `Dice` object for a new sequence.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. Three dice rolls appear in the integrated terminal.

## Further reading

- [Python tutorial: iterators](https://docs.python.org/3/tutorial/classes.html#iterators)
- [Python documentation: iterator types](https://docs.python.org/3/library/stdtypes.html#iterator-types)
- [Python documentation: `random.randint()`](https://docs.python.org/3/library/random.html#random.randint)