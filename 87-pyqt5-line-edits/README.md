# 87 - PyQt5 Line Edits

This lesson uses `QLineEdit` to accept a single line of text and a `QPushButton` to submit it.

## Setup

This example uses the PyQt5 dependency from [lesson 80](../80-pyqt5-gui-intro/). From the repository root, install it with the Python interpreter selected in VS Code:

```powershell
python -m pip install -r .\80-pyqt5-gui-intro\requirements.txt
```

If `python` refers to a different interpreter, use the selected interpreter's executable instead.

## `main.py`: entering a name

- `MainWindow` creates a window, a `QLineEdit` input, and a `Submit` button.
- `initUI()` positions and styles the widgets, sets the input's placeholder to `Enter your name`, and connects the button's `clicked` signal to `submit()`.
- `submit()` reads the current text with `line_edit.text()` and prints a greeting in the terminal. The example does not validate whether the input is empty.
- `QApplication`, `window.show()`, and the event loop create and display the window until it is closed.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. Enter a name and click **Submit** to see the greeting in the integrated terminal.

## Further reading

- [PyQt5 documentation](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt documentation: QLineEdit](https://doc.qt.io/qt-5/qlineedit.html)
- [Qt documentation: signals and slots](https://doc.qt.io/qt-5/signalsandslots.html)