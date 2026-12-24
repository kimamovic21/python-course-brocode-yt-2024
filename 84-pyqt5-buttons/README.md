# 84 - PyQt5 Buttons

This lesson uses `QPushButton` and Qt's signal-and-slot mechanism to respond to a button click.

## Setup

This example uses the PyQt5 dependency from [lesson 80](../80-pyqt5-gui-intro/). From the repository root, install it with the Python interpreter selected in VS Code:

```powershell
python -m pip install -r .\80-pyqt5-gui-intro\requirements.txt
```

If `python` refers to a different interpreter, use the selected interpreter's executable instead.

## `main.py`: responding to a click

- `MainWindow` creates a 500-by-500 window and a button labelled `Click me!`.
- `initUI()` sets the button's position and size, applies a font size, and connects its `clicked` signal to `on_click()`.
- When the button is clicked, `on_click()` prints `Button clicked!` in the terminal.
- `QApplication`, `window.show()`, and the event loop create and display the window until it is closed.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. The program is intended to open a desktop window; click the button to see the message in the integrated terminal.

A Qt Windows platform plugin startup error was reported for this lesson. The plugin file was found during investigation, but the cause of the error has not yet been confirmed.

## Further reading

- [PyQt5 documentation](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt documentation: QPushButton](https://doc.qt.io/qt-5/qpushbutton.html)
- [Qt documentation: signals and slots](https://doc.qt.io/qt-5/signalsandslots.html)