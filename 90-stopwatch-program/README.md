# 90 - Stopwatch

This lesson builds a stopwatch with PyQt5. Its window displays elapsed time and provides Start, Stop, and Reset buttons.

## Setup

This example uses the PyQt5 dependency from [lesson 80](../80-pyqt5-gui-intro/). From the repository root, install it with the Python interpreter selected in VS Code:

```powershell
python -m pip install -r .\80-pyqt5-gui-intro\requirements.txt
```

If `python` refers to a different interpreter, use the selected interpreter's executable instead.

## `main.py`: stopwatch controls

- `Stopwatch` creates a time value, a label, three buttons, and a `QTimer`. Vertical and horizontal layouts arrange the display and buttons, while a style sheet controls their appearance.
- **Start** starts the timer with a 10-millisecond interval. Each timeout calls `update_display()`, which adds 10 milliseconds and refreshes the label.
- **Stop** pauses the timer. Pressing Start again continues from the displayed value.
- **Reset** stops the timer and returns the display to `00:00:00.00`.
- `format_time()` formats hours, minutes, seconds, and hundredths of a second. Because the example adds a fixed amount per timer event, delayed events can make it less accurate than actual elapsed time. The `QTime` value wraps after 24 hours.
- `QApplication`, `stopwatch.show()`, and the event loop create and display the window until it is closed.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. Use the buttons in the stopwatch window to start, stop, and reset the display.

## Further reading

- [PyQt5 documentation](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt documentation: QTimer](https://doc.qt.io/qt-5/qtimer.html)
- [Qt documentation: QTime](https://doc.qt.io/qt-5/qtime.html)