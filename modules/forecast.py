from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt
from .weather_api import *
from .forecast_item import*
from datetime import *
from PyQt6.QtGui import QIcon
import os

NUMBER = 10

class Forecast(QFrame):
    def __init__(self, city_name):
        super().__init__()
        self.main_layout = QVBoxLayout()
        self.setLayout(self.main_layout)

        self.start_index = 0
        
        self.setStyleSheet("background-color: rgba(0, 0, 0, 0.2); border-radius: 10px")
        self.main_layout.setContentsMargins(16, 16, 16, 16)
        self.main_layout.setSpacing(16)
        self.main_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.setFixedSize(788, 157)
        
        self.today_frame = QFrame()
        self.today_frame.setStyleSheet("background-color: transparent")
        self.today_layout = QVBoxLayout()
        self.today_frame.setLayout(self.today_layout)
        
        self.data = get_weather(city_name, True)
        list_weather = self.data["list"]
        description = list_weather[0]["weather"][0]["description"].capitalize()
        
        self.today_layout.setContentsMargins(0, 0, 0, 0)
        self.today_frame.setFixedSize(756, 27)
        self.today_layout.setSpacing(16//2)
        self.main_layout.addWidget(self.today_frame)
        self.today_text = QLabel(text = description)
        
        self.today_text.setStyleSheet("font-size: 16px; font-weight: 500; color: rgba(255, 255, 255, 1)")
        self.today_layout.addWidget(self.today_text)
        
        self.line = QFrame()
        self.line.setFixedSize(756, 1)
        self.line.setStyleSheet("background-color: rgba(255, 255, 255, 0.2)")
        self.today_layout.addWidget(self.line)
        
        self.forecast_frame = QFrame()
        self.forecast_frame.setStyleSheet("background-color: transparent")
        self.forecast_frame.setFixedSize(756, 82)
        self.main_layout.addWidget(self.forecast_frame)
        
        self.forecast_layout = QHBoxLayout()
        self.forecast_layout.setContentsMargins(0, 0, 0, 0)
        self.forecast_layout.setSpacing(8)
        self.forecast_frame.setLayout(self.forecast_layout)

        self.left_button = QPushButton()
        self.left_button.setFixedSize(16, 16)
        self.forecast_layout.addWidget(self.left_button)
        self.left_path = os.path.abspath(os.path.join(__file__, "..", "..", "images", "left.svg"))
        self.left_button.setIcon(QIcon(self.left_path))
        self.left_button.clicked.connect(self.move_left)

        self.list_item = []
        for weather in list_weather:
            time = weather["dt_txt"][11:13]
            icon = weather["weather"][0]["icon"]
            temp = int(weather["main"]["temp"])
            item = ForecastItem(time, icon, temp)
            self.list_item.append(item) 
            self.forecast_layout.addWidget(item)

        self.right_button = QPushButton()
        self.right_button.setFixedSize(16, 16)
        self.forecast_layout.addWidget(self.right_button)
        self.right_path = os.path.abspath(os.path.join(__file__, "..", "..", "images", "right.svg"))
        self.right_button.setIcon(QIcon(self.right_path))
        self.right_button.clicked.connect(self.move_right)

        self.show_items()
        
    def show_items(self):
        for index, item in enumerate(self.list_item):
            if index >= self.start_index and index < self.start_index + NUMBER:
                item.show()   
            else:
                item.hide()

    def move_left(self):
        if self.start_index > 0:
            self.start_index -= 1
            self.show_items()

    def move_right(self):
        if self.start_index < 30:
            self.start_index += 1
            self.show_items()


# елемент.show() - показує елемент
# елемент.hide() - ховає елемент
"""
    Щоб з списку перебрати елементи та їх індекси - enumerate
    for index, елемент in enumerate(список):
"""
# Щоб на кнопку додати іконку -> button.setIcon(QIcon(шлях))

# "текст".capitalize() - робить перше слово в рядку з великої літери