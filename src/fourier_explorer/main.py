from scipy.io import wavfile
import numpy as np

import sys
from PyQt6.QtWidgets import QApplication
from .gui import MainWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()

    window.show()

    app.exec()