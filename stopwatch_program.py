# stopwatch program 

import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, QVBoxLayout)
from PyQt5.QtCore import QTimer, Qt 


class Stopwatch(QWidget): 
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 300, 200)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Stopwatch")
        self.label = QLabel("00:00:00", self)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("font-size: 48px; color: red; background-color: lightgray; padding: 20px;")

        self.start_button = QPushButton("Start", self)
        self.stop_button = QPushButton("Stop", self)
        self.reset_button = QPushButton("Reset", self)

        vbox = QVBoxLayout()
        vbox.addWidget(self.label)
        vbox.addWidget(self.start_button)
        vbox.addWidget(self.stop_button)
        vbox.addWidget(self.reset_button)
        self.setLayout(vbox)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_time)

        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)
        self.reset_button.clicked.connect(self.reset)

        self.elapsed_time = 0

    def start(self):
        if not self.timer.isActive():
            self.timer.start(1000)  # Update every second

    def stop(self):
        if self.timer.isActive():
            self.timer.stop()

    def reset(self):
        self.stop()
        self.elapsed_time = 0
        self.label.setText("00:00:00")

    def update_time(self):
        self.elapsed_time += 1
        hours = (self.elapsed_time // 3600) % 24
        minutes = (self.elapsed_time // 60) % 60
        seconds = self.elapsed_time % 60
        time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        self.label.setText(time_str)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    stopwatch = Stopwatch()
    stopwatch.show()
    sys.exit(app.exec_())


