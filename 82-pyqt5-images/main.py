import sys
from pathlib import Path

from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QPixmap


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 500, 500)

        label = QLabel(self)
        label.setGeometry(0, 0, 500, 500)

        image_path = Path(__file__).resolve().parent / "profile_pic.jpg"
        pixmap = QPixmap(str(image_path))
        if pixmap.isNull():
            raise RuntimeError(f"Could not load image: {image_path}")
        label.setPixmap(pixmap)

        label.setScaledContents(True)

        label.setGeometry(
            (self.width() - label.width()) // 2,
            (self.height() - label.height()) // 2,
            label.width(),
            label.height(),
        )


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
