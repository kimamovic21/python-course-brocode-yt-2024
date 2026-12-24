# 86 - PyQt5 Radio Buttons

Radio buttons let a user select one option from a group. This lesson uses two `QButtonGroup` objects to keep two sets of choices independent.

## Setup

This example uses the PyQt5 dependency from [lesson 80](../80-pyqt5-gui-intro/). From the repository root, install it with the Python interpreter selected in VS Code:

```powershell
python -m pip install -r .\80-pyqt5-gui-intro\requirements.txt
```

If `python` refers to a different interpreter, use the selected interpreter's executable instead.

## `main.py`: grouping choices

- `MainWindow` creates five radio buttons and positions them vertically. A style sheet sets their font and padding.
- The first `QButtonGroup` contains Visa, Mastercard, and Gift Card; the second contains In-Store and Online. Each group allows one selection independently of the other.
- Each button's `toggled` signal is connected to `radio_button_changed()`. The handler uses `sender()` to identify the button and prints its text only when it is checked.
- `QApplication`, `window.show()`, and the event loop create and display the window until it is closed.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. Select options in the window to see the selected values in the integrated terminal.

## Further reading

- [PyQt5 documentation](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt documentation: QRadioButton](https://doc.qt.io/qt-5/qradiobutton.html)
- [Qt documentation: QButtonGroup](https://doc.qt.io/qt-5/qbuttongroup.html)