# 88 - PyQt5 Style Sheets

Qt style sheets use CSS-like syntax to customize the appearance of widgets. This example styles three buttons in a horizontal layout.

## Setup

This example uses the PyQt5 dependency from [lesson 80](../80-pyqt5-gui-intro/). From the repository root, install it with the Python interpreter selected in VS Code:

```powershell
python -m pip install -r .\80-pyqt5-gui-intro\requirements.txt
```

If `python` refers to a different interpreter, use the selected interpreter's executable instead.

## `main.py`: styling buttons

- `MainWindow` creates three numbered buttons. A central widget and `QHBoxLayout` arrange them horizontally.
- `setObjectName()` assigns each button an identifier used by the style sheet.
- The `QPushButton` selector applies a common font, padding, margin, border, and rounded corners to all three buttons.
- The `QPushButton#button1`, `#button2`, and `#button3` selectors give the buttons different HSL background colors.
- The corresponding `:hover` rules change each background color when the pointer is over the button.
- `QApplication`, `window.show()`, and the event loop create and display the window until it is closed.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. Move the pointer over each button to see its hover style.

## Further reading

- [PyQt5 documentation](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt documentation: style sheets](https://doc.qt.io/qt-5/stylesheet.html)
- [Qt documentation: style sheet selectors](https://doc.qt.io/qt-5/stylesheet-syntax.html#selector-types)