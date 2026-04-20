# PyQt5 checkboxes

import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QCheckBox)

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 300, 200)
        self.checkbox1 = QCheckBox("Do you like ice cream? ", self)
        self.initUI()

    def initUI(self):
     
        self.checkbox1.setGeometry(10, 0, 500, 100)
        self.checkbox1.setStyleSheet("font-size: 16px;"
                                    "color: blue;"
                                    "padding: 10px;")
        self.checkbox1.setChecked(False)
        self.checkbox1.stateChanged.connect(self.on_checkbox_state_changed)

    def on_checkbox_state_changed(self, state):
        if state == 2:  # Checked
            print("Checkbox is checked!")
        else:
            print("Checkbox is unchecked!")

         
 

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

