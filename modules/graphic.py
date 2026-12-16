from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt
from .weather_api import *
from datetime import *
import os

class Graphic(QFrame):
    def __init__(self, city_name):
        super().__init__()
        self.main_layout = QVBoxLayout()
        self.setLayout(self.main_layout)

        self.setStyleSheet("background-color: rgba(0, 0, 0, 0.2); border-radius: 10px")
        self.main_layout.setContentsMargins(16, 16, 16, 16)
        self.main_layout.setSpacing(16)
        self.main_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.setFixedSize(788, 197)
        
        self.today_frame = QFrame()
        self.today_frame.setStyleSheet("background-color: transparent")
        self.today_layout = QVBoxLayout()
        self.today_frame.setLayout(self.today_layout)
        
        self.data = get_weather(city_name, True)
        list_weather = self.data["list"]
        
        self.today_layout.setContentsMargins(0, 0, 0, 0)
        self.today_frame.setFixedSize(756, 27)
        self.today_layout.setSpacing(16//2)
        self.main_layout.addWidget(self.today_frame)
        self.today_text = QLabel(text = "Прогноз на 12 годин")
        
        self.today_text.setStyleSheet("font-size: 16px; font-weight: 500; color: rgba(255, 255, 255, 1)")
        self.today_layout.addWidget(self.today_text)
        
        self.line = QFrame()
        self.line.setFixedSize(756, 1)
        self.line.setStyleSheet("background-color: rgba(255, 255, 255, 0.2)")
        self.today_layout.addWidget(self.line)
        
