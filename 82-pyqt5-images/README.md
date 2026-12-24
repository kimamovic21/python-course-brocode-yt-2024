# 82 - PyQt5 Images

This lesson displays an image in a PyQt5 window using `QPixmap` and `QLabel`.

## Setup

This example uses the PyQt5 dependency from [lesson 80](../80-pyqt5-gui-intro/). From the repository root, install it with the Python interpreter selected in VS Code:

```powershell
python -m pip install -r .\80-pyqt5-gui-intro\requirements.txt
```

Keep `profile_pic.jpg` next to `main.py` in this lesson folder.

## `main.py`: displaying an image

- `MainWindow` creates a 500-by-500 window and a `QLabel` of the same size.
- `Path(__file__).resolve().parent` locates this lesson folder, so the image path does not depend on the terminal's working directory.
- `QPixmap` loads `profile_pic.jpg`. If loading fails, the program raises an error instead of silently showing an empty label.
- `setPixmap()` assigns the image to the label. `setScaledContents(True)` scales the image to fit the label, and the final `setGeometry()` call centers the label within the window.
- `QApplication`, `window.show()`, and the event loop create and display the window until it is closed.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. The program opens a window containing the image; close the window to end the program.

## Further reading

- [PyQt5 documentation](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt documentation: QPixmap](https://doc.qt.io/qt-5/qpixmap.html)
- [Qt documentation: QLabel](https://doc.qt.io/qt-5/qlabel.html)