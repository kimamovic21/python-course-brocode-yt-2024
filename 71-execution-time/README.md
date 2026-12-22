# 71 - Execution Time

The `time.perf_counter()` function provides a high-resolution counter for measuring elapsed time. Take one reading before the work and another after it, then subtract the first from the second.

## `main.py`: timing a calculation

- `start_time` records the counter before the calculation begins.
- `sum()` adds the squares of the integers from `0` through `999,999`. A generator expression supplies the values without creating a separate list.
- `end_time` records the counter after the calculation finishes.
- Subtracting `start_time` from `end_time` gives the elapsed duration in seconds.
- The program prints both the calculated sum and the duration to six decimal places. The measured duration varies by computer and system load.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The sum and measured duration appear in the integrated terminal.

## Further reading

- [Python documentation: `time.perf_counter()`](https://docs.python.org/3/library/time.html#time.perf_counter)
- [Python documentation: `time`](https://docs.python.org/3/library/time.html)