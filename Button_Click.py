

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton

def say_hello():
    print("Somtus!")

app = QApplication(sys.argv)

window = QWidget()
window.setGeometry(100, 100, 300, 200)

button = QPushButton("Click Me", window)
button.clicked.connect(say_hello)

window.show()

sys.exit(app.exec_())


