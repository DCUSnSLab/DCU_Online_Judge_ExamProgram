import sys
from PyQt6.QtWidgets import QApplication

from src.ui import MainWindow


def main():
    """Application entry point"""
    app = QApplication(sys.argv)
    app.setApplicationName("DCU Code Program")

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
