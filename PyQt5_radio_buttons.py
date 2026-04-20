# PyQt5 radio buttons 

import sys 
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QRadioButton)  


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 300, 200)
        self.radio1 = QRadioButton("Option 1", self)
        self.radio2 = QRadioButton("Option 2", self)
        self.initUI()

    def initUI(self):
        self.radio1.setGeometry(10, 0, 500, 100)
        self.radio1.setStyleSheet("font-size: 16px;"
                                  "color: blue;"
                                  "padding: 10px;")
        self.radio1.setChecked(False)
        self.radio1.toggled.connect(self.on_radio_button_toggled)

        self.radio2.setGeometry(10, 50, 500, 100)
        self.radio2.setStyleSheet("font-size: 16px;"
                                  "color: green;"
                                  "padding: 10px;")
        self.radio2.setChecked(False)
        self.radio2.toggled.connect(self.on_radio_button_toggled)

    def on_radio_button_toggled(self):
        if self.radio1.isChecked():
            print("Option 1 is selected!")
        elif self.radio2.isChecked():
            print("Option 2 is selected!")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
