import sys
import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout)
from PyQt5.QtCore import Qt


class WeatherApp(QWidget):

    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 400, 200)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather API App")

        self.city_input = QLineEdit(self)
        self.city_input.setPlaceholderText("Enter city name")

        self.get_weather_button = QPushButton("Get Weather", self)

        self.result_label = QLabel("", self)
        self.result_label.setAlignment(Qt.AlignCenter)

        vbox = QVBoxLayout()
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.result_label)
        self.setLayout(vbox)

        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):
        city = self.city_input.text()

        if not city:
            self.result_label.setText("Please enter a city name.")
            return

        api_key = "d8d5f776110e4f8abfb15830260503"   # 👈 Put your key here
        url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"

        try:
            response = requests.get(url)
            data = response.json()

            if response.status_code == 200:
                temp = data['current']['temp_c']
                description = data['current']['condition']['text']
                country = data['location']['country']


                self.result_label.setText(
                    f"Country: {country}\n"
                    f"Temperature: {temp}°C\n"
                    f"Condition: {description}"
                )
            else:
                self.result_label.setText("City not found. Try again.")

        except Exception as e:
            self.result_label.setText("Error connecting to server.")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = WeatherApp()
    window.show()
    sys.exit(app.exec_())

    