# 83 - PyQt5 Layout Managers

Layout managers arrange widgets within a window. Qt provides vertical, horizontal, and grid layouts that adapt to the available space.

## Setup

This lesson uses the PyQt5 dependency from [lesson 80](../80-pyqt5-gui-intro/). From the repository root, install it with the Python interpreter selected in VS Code:

```powershell
python -m pip install -r .\80-pyqt5-gui-intro\requirements.txt
```

If `python` refers to a different interpreter, use the selected interpreter's executable instead.

## `main.py`: arranging labels

- `MainWindow` creates a central `QWidget` and five numbered `QLabel` widgets, each with a different background color.
- `QVBoxLayout` adds the labels vertically; `QHBoxLayout` adds them horizontally.
- `QGridLayout` positions the labels using zero-based row and column coordinates. For example, `grid.addWidget(label1, 0, 0)` targets the first row and first column.
- `QApplication`, `window.show()`, and the event loop create and display the window until it is closed.

A widget can have only one installed layout. The current example calls `setLayout()` three times on the same central widget and reuses the same labels, so the three layouts are not displayed as independent examples and Qt may issue warnings. To experiment with one arrangement, install only that layout on the central widget.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. The program opens a desktop window; close it to end the program.

## Further reading

- [PyQt5 documentation](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt documentation: layout management](https://doc.qt.io/qt-5/layout.html)
- [Qt documentation: QGridLayout](https://doc.qt.io/qt-5/qgridlayout.html)