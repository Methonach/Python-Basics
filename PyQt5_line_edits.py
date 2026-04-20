# PyQt5 line edits 

import sys 
from PyQt5.QtWidgets import (QApplication, QWidget,QPushButton, QLineEdit, QVBoxLayout)     


class MainWindow(QWidget):
    def __init__(self): 
        super().__init__()
        self.setGeometry(100, 100, 300, 200)
        self.line_edit1 = QLineEdit(self)
        self.line_edit2 = QLineEdit(self)
        self.button = QPushButton("Submit", self)
        self.initUI()   

    def initUI(self): 
        self.line_edit1.setGeometry(10, 10, 200, 30)
        self.line_edit1.setPlaceholderText("Enter your name")
        self.line_edit1.setStyleSheet("font-size: 16px;"
                                     "color: blue;"
                                     "padding: 5px;")

        self.line_edit2.setGeometry(10, 50, 200, 30)
        self.line_edit2.setPlaceholderText("Enter your email")
        self.line_edit2.setStyleSheet("font-size: 16px;"
                                     "color: green;"
                                     "padding: 5px;")
        self.button.setGeometry(10, 90, 100, 30)
        self.button.setStyleSheet("font-size: 16px;"
                                  "color: white;"
                                  "background-color: blue;"
                                  "padding: 5px;")
        
        self.button.clicked.connect(self.submit)

    def submit(self):
        name = self.line_edit1.text()
        email = self.line_edit2.text()
        print(f"Name: {name}, Email: {email}")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


