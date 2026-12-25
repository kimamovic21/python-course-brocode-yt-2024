# 89 - Digital Clock

This lesson builds a digital clock with PyQt5. It displays the current local time and updates it once per second.

## Setup

This example uses the PyQt5 dependency from [lesson 80](../80-pyqt5-gui-intro/). From the repository root, install it with the Python interpreter selected in VS Code:

```powershell
python -m pip install -r .\80-pyqt5-gui-intro\requirements.txt
```

If `python` refers to a different interpreter, use the selected interpreter's executable instead.

## `main.py`: updating the clock

- `DigitalClock` extends `QWidget` and creates a `QLabel` for the time and a `QTimer` for updates.
- `initUI()` sets the window title and size, places the label in a vertical layout, centers its text, and applies green text on a black background. The example uses the system's default font.
- The timer's `timeout` signal calls `update_time()` every 1,000 milliseconds. An initial call displays the time without waiting for the first timeout.
- `QTime.currentTime()` gets the current local time. `toString("hh:mm:ss AP")` formats it with hours, minutes, seconds, and an AM/PM indicator, and `setText()` updates the label.
- `QApplication`, `clock.show()`, and the event loop create and display the clock until it is closed.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. The clock opens in a separate window.

## Further reading

- [PyQt5 documentation](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt documentation: QTimer](https://doc.qt.io/qt-5/qtimer.html)
- [Qt documentation: QTime](https://doc.qt.io/qt-5/qtime.html)