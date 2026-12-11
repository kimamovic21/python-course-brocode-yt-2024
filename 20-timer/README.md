# 20 - Countdown Timer

This program counts down from a user-provided duration in seconds and displays the remaining time as hours, minutes, and seconds.

## How `main.py` works

1. The program asks for the timer duration and converts the input to an integer.
2. A `while` loop asks again until the duration is a positive number of seconds.
3. The `timer()` function counts down from that duration to 1 using `range()`.
4. On each iteration, integer division (`//`) and the modulo operator (`%`) convert the remaining seconds into hours, minutes, and seconds. The `:02d` format specifier displays each part with at least two digits.
5. The program prints the formatted time and remaining seconds, then `time.sleep(1)` pauses for one second before the next iteration.
6. When the countdown finishes, the program prints `Time is up!`.

The timer runs in real time, so a duration of 60 seconds takes about one minute to complete. Press **Ctrl+C** in the terminal if you need to stop it early.

## Run the timer

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor. Enter a positive whole number of seconds in the integrated terminal.

## Further reading

- [Python documentation: `time.sleep()`](https://docs.python.org/3/library/time.html#time.sleep)
- [Python documentation: `range()`](https://docs.python.org/3/library/stdtypes.html#range)
- [Python tutorial: `while` statements](https://docs.python.org/3/tutorial/controlflow.html#while-statements)