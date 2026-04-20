# PyQt5 introduction


import sys 

from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QIcon, QFont
from PyQt5.QtCore import Qt


class MainWindow(QMainWindow):

    def __init__(self):
        
        super().__init__()
        self.setWindowTitle("My Window")
        self.setGeometry(100, 100, 400, 300)
        self.setWindowIcon(QIcon("icon.jpg")) # Set the window icon (make sure to have an icon.png file)
       
        label = QLabel("Hello, PyQt5!", self)
        label.setFont(QFont("Arial", 40))
        label.setGeometry(0, 0, 500, 100)
        label.setStyleSheet("color: blue;" 
                            "background-color: lightgray;"
                            "font-weight: bold;"
                            "font-size: 24px;"
                            "font-style: italic;" 
                             )
        
        label.setAlignment(Qt.AlignCenter) # Center the text in the label
       

def main():
        app = QApplication(sys.argv)
        window = MainWindow()
        window.show()
        sys.exit(app.exec_())



if __name__ == "__main__":
     main()

