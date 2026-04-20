# PyQt5 images 

import sys 

from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QPixmap



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 400, 300)

        label = QLabel(self)
        label.setGeometry(50, 50, 300, 200)

        pixmap = QPixmap('icon.jpg')  # Replace with your image path
        label.setPixmap(pixmap)
      
        label.setScaledContents(True)  # Scale the image to fit the label

        label.setGeometry(self.width() // 2 - label.width() // 2, 
                          self.height() // 2 - label.height() // 2, 
                          label.width(), 
                          label.height())  # Set the label geometry to match the pixmap size


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()      






