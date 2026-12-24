# 81 - PyQt5 Labels

This lesson uses `QLabel` to display and style text in a PyQt5 window.

## Setup

This example uses the same PyQt5 dependency as [lesson 80](../80-pyqt5-gui-intro/). From the repository root, install it using the Python interpreter selected in VS Code:

```powershell
python -m pip install -r .\80-pyqt5-gui-intro\requirements.txt
```

If `python` refers to a different interpreter, use the selected interpreter's executable instead.

## `main.py`: a styled label

- `MainWindow` extends `QMainWindow` and sets its initial position and size with `setGeometry(700, 300, 500, 500)`.
- `QLabel("Hello", self)` creates a text label attached to the window. `setGeometry(0, 0, 500, 100)` positions it at the top and sets its size.
- `QFont("Arial", 40)` sets the font family and point size. The style sheet sets the text and background colors, bold and italic styling, and an underline.
- The commented-out `setAlignment()` lines show alternative vertical and horizontal alignments. They are not active; `|` combines alignment flags, and `Qt.AlignCenter` centers in both directions.
- `QApplication` starts the application, `window.show()` displays the window, and `app.exec_()` runs the event loop until the window closes.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. The example is intended to show a separate window containing a styled `Hello` label rather than print the label in the terminal.

In the current Python 3.15 environment, a PyQt5 access violation was observed during `QApplication` creation while investigating startup. The cause has not yet been confirmed, so opening the window may require further troubleshooting.

## Further reading

- [PyQt5 documentation](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt documentation: QLabel](https://doc.qt.io/qt-5/qlabel.html)
- [Qt documentation: style sheets](https://doc.qt.io/qt-5/stylesheet.html)
- [Qt documentation: alignment flags](https://doc.qt.io/qt-5/qt.html#AlignmentFlag-enum)