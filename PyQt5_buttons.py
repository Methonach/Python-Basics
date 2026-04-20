# PyQt5 buttons 

import sys 
from PyQt5.QtWidgets import (QMainWindow, QApplication, QPushButton, QLabel, QVBoxLayout, QWidget)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 400, 300)
        self.button = QPushButton("Click Me", self)
        self.label = QLabel("Hello, PyQt5!", self)
        self.initUI()

    def initUI(self):
         
        self.button.setGeometry(150, 100, 100, 50)
        self.button.setStyleSheet("background-color: lightblue; font-size: 16px;")
        self.button.clicked.connect(self.on_button_click)

        self.label.setGeometry(150, 50, 200, 30)
        self.label.setStyleSheet("font-size: 18px; color: green;")

    def on_button_click(self):
        print("Button clicked!")
        self.button.setText("Clicked!")
        self.button.setDisabled(True)
        self.label.setText("Button was clicked!")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())




