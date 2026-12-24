# 80 - Introduction to PyQt5

This lesson creates a simple desktop window with PyQt5, Python bindings for the Qt framework.

## Setup

Install the dependency using the same Python interpreter selected in VS Code. From the repository root, run:

```powershell
python -m pip install -r .\80-pyqt5-gui-intro\requirements.txt
```

If `python` in the terminal refers to a different interpreter, use the selected interpreter's executable instead. In VS Code, choose it with **Python: Select Interpreter**.

## `main.py`: creating a window

- `MainWindow` extends `QMainWindow` and initializes the parent class with `super().__init__()`.
- `setWindowTitle()` sets the window title, while `setGeometry(700, 300, 500, 500)` sets its initial position and size in pixels.
- `QApplication(sys.argv)` creates the application and receives command-line arguments. The program creates and shows a `MainWindow`.
- `app.exec_()` starts Qt's event loop, which keeps the window responsive until it closes. `sys.exit()` passes the event loop's return code to the operating system.
- The main guard runs `main()` when the file is executed directly.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. A desktop window titled **My cool first GUI** opens; close it to end the program.

## Further reading

- [PyQt5 documentation](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt documentation: QMainWindow](https://doc.qt.io/qt-5/qmainwindow.html)
- [Qt documentation: QApplication](https://doc.qt.io/qt-5/qapplication.html)