# 33 - Default Arguments

This folder contains two examples of function parameters with default values.

## `main.py`: price calculation

- `net_price(price, tax_rate=0.08, discount=0)` requires a `price`; `tax_rate` and `discount` are optional because they have default values.
- The function calculates the price plus tax minus the discount, then returns the result.
- `net_price(500)` uses both defaults and returns `540`.
- `net_price(500, 0.1)` overrides the tax rate with `10%` and keeps the default discount, returning `550`.
- `net_price(500, 0.08, 50)` supplies both optional arguments, returning `490`.

Parameters with default values must come after required positional parameters in a function definition.

## `count.py`: optional starting value

- `count(end, start=0)` requires an end value and defaults the start value to `0`.
- The `for` loop uses `range(start, end + 1)` so that the specified end number is included.
- `count(30, 10)` prints numbers from 10 through 30, pauses for one second after each number, then prints `DONE`.

## Run an example

Open `main.py` or `count.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor. The `count.py` example takes about 21 seconds to complete.

## Further reading

- [Python tutorial: defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python tutorial: default argument values](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values)
- [Python documentation: `range()`](https://docs.python.org/3/library/stdtypes.html#range)
- [Python documentation: `time.sleep()`](https://docs.python.org/3/library/time.html#time.sleep)