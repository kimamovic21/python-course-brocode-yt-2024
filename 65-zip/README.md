# 65 - `zip()`

The built-in `zip()` function combines items from multiple iterables into tuples. It returns an iterator, so the pairs can be processed one at a time in a loop.

## `main.py`: combining related data

- The `names`, `ages`, and `jobs` lists contain related values in matching positions.
- `zip(names, ages, jobs)` groups the first value from each list, then the second value from each list, and so on.
- The `for` loop unpacks each group into `name`, `age`, and `job` and prints a sentence using the matching data.
- `zip()` stops when the shortest input iterable is exhausted. Here, all three lists have the same length, so all three people are printed.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The paired data appears in the integrated terminal.

## Further reading

- [Python documentation: `zip()`](https://docs.python.org/3/library/functions.html#zip)
- [Python tutorial: looping techniques](https://docs.python.org/3/tutorial/datastructures.html#looping-techniques)