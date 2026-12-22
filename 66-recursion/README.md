# 66 - Recursion

Recursion is a technique where a function calls itself to solve a problem in smaller steps. A recursive function needs a base case that stops the calls and a recursive case that moves toward that base case.

## `main.py`: walking steps and calculating a factorial

- The first `walk()` definition uses a `for` loop. The later `walk()` definition calls itself with one fewer step and prints after that call returns. Because the second definition uses the same name, it replaces the first one.
- `walk(100)` calls the recursive version. Its base case is `steps == 0`, which stops further calls. As the calls return, the function prints steps from 1 through 100.
- The first `factorial()` definition uses a loop. The second definition replaces it with a recursive implementation.
- The recursive factorial's base case returns `1` when `x == 1`. Otherwise, it returns `x * factorial(x - 1)`. For `factorial(10)`, the calls continue down to `factorial(1)`, then their results multiply back up to `3628800`.
- Only the final definition of each function is used by the calls in this file. Both recursive examples use positive integer inputs; the factorial implementation expects `x` to be at least `1`.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The walking steps and factorial result appear in the integrated terminal.

## Further reading

- [Python glossary: recursion](https://docs.python.org/3/glossary.html#term-recursion)
- [Python tutorial: defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)