from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt
from .weather_api import *
from .image import MyImage

class CurrentWeather(QFrame):
    def __init__(self, city_name):
        super().__init__()
        self.main_layout = QVBoxLayout()
        self.setLayout(self.main_layout)
        
        self.setStyleSheet("background-color: rgba(0, 0, 0, 0.2); border-radius: 10px")
        self.main_layout.setContentsMargins(16, 16, 16, 16)
        self.main_layout.setSpacing(16)
        self.main_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.setFixedSize(390,303)
        
        self.position_frame = QFrame()
        self.position_frame.setStyleSheet("background-color: transparent")
        self.position_layout = QVBoxLayout()
        self.position_frame.setLayout(self.position_layout)
        
        self.position_layout.setContentsMargins(0, 0, 0, 0)
        self.position_frame.setFixedSize(358,27)
        self.position_layout.setSpacing(16//2)
        self.main_layout.addWidget(self.position_frame)
        self.position_text = QLabel(text = "Поточна позиція")
        self.position_text.setStyleSheet("font-size: 16px; font-weight: 500; color: rgba(255, 255, 255, 1)")
        self.position_layout.addWidget(self.position_text)
        
        self.line = QFrame()
        self.line.setFixedSize(358, 1)
        self.line.setStyleSheet("background-color: rgba(255, 255, 255, 0.2)")
        self.position_layout.addWidget(self.line)
        
        self.data = get_weather(city_name)
                
        temp = int(self.data["main"]["temp"])
        temp_max = int(self.data["main"]["temp_max"])
        temp_min = int(self.data["main"]["temp_min"])
        description = self.data["weather"][0]["description"].capitalize()
        icon = self.data["weather"][0]["icon"]
        
        self.label_name = QLabel(city_name)
        self.label_name.setStyleSheet("font-size: 44px; font-weight: 500; color: white; background-color: transparent")
        self.main_layout.addWidget(self.label_name, alignment=Qt.AlignmentFlag.AlignCenter)

        self.frame_temp = QFrame()
        self.frame_temp.setStyleSheet("background-color: transparent")
        self.frame_temp.setFixedHeight(87)
        self.layout_temp = QHBoxLayout()
        self.frame_temp.setLayout(self.layout_temp)
        self.layout_temp.setContentsMargins(0, 0, 0, 0)
        self.layout_temp.setSpacing(8)

        self.main_layout.addWidget(self.frame_temp, alignment=Qt.AlignmentFlag.AlignCenter)

        self.image_temp = MyImage(f"icons/{icon}.png", 76, 76)
        self.layout_temp.addWidget(self.image_temp)

        self.label_temp = QLabel(f'{temp}°')
        self.label_temp.setStyleSheet("font-size: 74px; font-weight: 500; color: white; background-color: transparent")
        self.layout_temp.addWidget(self.label_temp)

        self.label_description = QLabel(description)
        self.label_description.setStyleSheet("font-size: 24px; font-weight: 500; color: white; background-color: transparent")
        self.main_layout.addWidget(self.label_description, alignment=Qt.AlignmentFlag.AlignCenter)

        self.label_max_min_temp = QLabel(f'Макс.:{temp_max}°, мін.:{temp_min}°')
        self.label_max_min_temp.setStyleSheet("font-size: 16px; font-weight: 500; color: rgba(255, 255, 255, 0.8); background-color: transparent")
        self.main_layout.addWidget(self.label_max_min_temp, alignment=Qt.AlignmentFlag.AlignCenter)