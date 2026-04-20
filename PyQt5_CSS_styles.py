# PyQt5 CSS styles  

import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QPushButton, QVBoxLayout, QLabel, QHBoxLayout, QGridLayout, QMainWindow)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 400, 300)
        self.Button1 = QPushButton("Button 1", self)
        self.Button2 = QPushButton("Button 2", self)
        self.Button3 = QPushButton("Button 3", self)
        self.initUI()

    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        self.Button1.setStyleSheet("background-color: red;"
                                   "color: white;"
                                   "font-size: 16px;"
                                   "padding: 10px;")
        self.Button2.setStyleSheet("background-color: green;"
                                   "color: white;"
                                   "font-size: 16px;"
                                   "padding: 10px;")
        self.Button3.setStyleSheet("background-color: blue;"
                                   "color: white;"
                                   "font-size: 16px;"
                                   "padding: 10px;")

        vbox = QVBoxLayout()
        vbox.addWidget(self.Button1)
        vbox.addWidget(self.Button2)
        vbox.addWidget(self.Button3)

        central_widget.setLayout(vbox)  



if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

