from PyQt6.QtWidgets import *
from .weather_api import*
from PyQt6.QtCore import Qt

class City(QFrame):
    def __init__(self, city_name):
        super().__init__()
        self.main_layout = QVBoxLayout()
        self.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(8,8,8,8)
        self.main_layout.setSpacing(8)
        self.setFixedSize(330,90)
        
        self.data = get_weather(city_name)
        
        temp = int(self.data["main"]["temp"])
        temp_max = self.data["main"]["temp_max"]
        temp_min = self.data["main"]["temp_min"]
        description = self.data["weather"][0]["description"]
        self.up_frame = QFrame()
        self.up_frame.setFixedSize(314, 52)
        self.up_layout = QHBoxLayout()
        self.up_frame.setLayout(self.up_layout)
        self.up_layout.setContentsMargins(0, 0, 0, 0)
        self.up_layout.setAlignment(Qt.AlignmentFlag.AlignJustify)
        self.label_name = QLabel(city_name)
        self.up_layout.addWidget(self.label_name)
        self.label_temp = QLabel(f'{temp}°')
        self.up_layout.addWidget(self.label_temp)
        self.main_layout.addWidget(self.up_frame)
        