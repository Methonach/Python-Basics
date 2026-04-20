# PyQt5 layout managers  
 
from py_compile import main
import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QPushButton, QMainWindow, QLabel)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 400, 300)
        self.initUI()



    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        label1 = QLabel("Hello, PyQt5!", self)
        label2 = QLabel("Hello, PyQt5!", self)
        label3 = QLabel("Hello, PyQt5!", self)
        label4 = QLabel("Hello, PyQt5!", self)
        label5 = QLabel("Hello, PyQt5!", self)

        label1.setStyleSheet("background-color: red;")
        label2.setStyleSheet("background-color: Yellow;")
        label3.setStyleSheet("background-color: green;")
        label4.setStyleSheet("background-color: blue;")
        label5.setStyleSheet("background-color: lightgray;")

        vbox = QVBoxLayout()
        vbox.addWidget(label1)
        vbox.addWidget(label2)
        vbox.addWidget(label3)
        vbox.addWidget(label4)
        vbox.addWidget(label5)

        central_widget.setLayout(vbox)

def main():
        app = QApplication(sys.argv)
        window = MainWindow()
        window.show()
        sys.exit(app.exec_())

if __name__ == '__main__':
    main()
         





