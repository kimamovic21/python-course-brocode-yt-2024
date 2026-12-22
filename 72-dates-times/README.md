# 72 - Dates and Times

Python's built-in `datetime` module provides types for working with dates, times, and combinations of both.

## `main.py`: creating, formatting, and comparing dates

- `datetime.date(2026, 12, 22)` creates a date for December 22, 2026. `datetime.date.today()` returns the current local date.
- `datetime.time(12, 30, 0)` creates a time representing 12:30:00. `datetime.datetime.now()` returns the current local date and time.
- `strftime("%H:%M:%S %m-%d-%Y")` formats that date and time as a string, for example `15:19:01 12-22-2026`. The result replaces the original `datetime` value in `now`.
- `target_datetime` represents January 2, 2030 at 12:30:01. The program compares it with a new reading of the current local date and time.
- If the target is earlier than the current time, the program prints `Target date has passed`. Otherwise, including when both values are equal, it prints `Target date has NOT passed`.

The created `date`, `today`, `time`, and formatted `now` values demonstrate the API but are not printed or used in the comparison. The `datetime` values used here have no timezone information, so the comparison uses the system's local time.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The comparison result appears in the integrated terminal and depends on the system's current date and time.

## Further reading

- [Python documentation: `datetime`](https://docs.python.org/3/library/datetime.html)
- [Python documentation: `strftime()` format codes](https://docs.python.org/3/library/datetime.html#strftime-and-strptime-format-codes)