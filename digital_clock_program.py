# digital clock program 

import time
import sys 

from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QVBoxLayout)
from PyQt5.QtCore import QTimer, Qt 


class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 300, 200)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Digital Clock")
        self.label = QLabel(self)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("font-size: 48px; color: blue; background-color: lightgray; padding: 20px;")
        
        vbox = QVBoxLayout()
        vbox.addWidget(self.label)
        self.setLayout(vbox)

        timer = QTimer(self)
        timer.timeout.connect(self.update_time)
        timer.start(1000)  # Update every second

    def update_time(self):
        current_time = time.strftime("%H:%M:%S")
        self.label.setText(current_time)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    clock = DigitalClock()
    clock.show()
    sys.exit(app.exec_())


