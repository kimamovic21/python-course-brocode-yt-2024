# 85 - PyQt5 Checkboxes

This lesson uses `QCheckBox` to respond when a checkbox's state changes.

## Setup

This example uses the PyQt5 dependency from [lesson 80](../80-pyqt5-gui-intro/). From the repository root, install it with the Python interpreter selected in VS Code:

```powershell
python -m pip install -r .\80-pyqt5-gui-intro\requirements.txt
```

If `python` refers to a different interpreter, use the selected interpreter's executable instead.

## `main.py`: responding to checkbox changes

- `MainWindow` creates a window and a checkbox labelled `Do you like food?`.
- `initUI()` sets the checkbox's position, size, and font, then connects its `stateChanged` signal to `checkbox_changed()`.
- When the state is `Qt.Checked`, the handler prints `You like food`. For any other state, it prints `You DO NOT like food`.
- `QApplication`, `window.show()`, and the event loop create and display the window until it is closed.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. Select and clear the checkbox to see its messages in the integrated terminal.

## Further reading

- [PyQt5 documentation](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt documentation: QCheckBox](https://doc.qt.io/qt-5/qcheckbox.html)
- [Qt documentation: signals and slots](https://doc.qt.io/qt-5/signalsandslots.html)