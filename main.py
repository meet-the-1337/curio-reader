#!/usr/bin/env python3
import sys
import os

# Set application working dir
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from ui import CurioReaderWindow

def main():
    # On Linux, prefer Wayland and fall back to X11; other platforms use Qt's default
    if sys.platform.startswith("linux"):
        os.environ.setdefault("QT_QPA_PLATFORM", "wayland;xcb")
    app = QApplication(sys.argv)
    app.setApplicationName("curio-reader")
    app.setDesktopFileName("curio-reader")

    window = CurioReaderWindow()
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()
