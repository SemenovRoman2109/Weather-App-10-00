from PyQt6.QtWidgets import *
from .weather_api import*
from PyQt6.QtCore import Qt
from datetime import *

class City(QFrame):
    def __init__(self, city_name, selected = False):
        super().__init__()
        self.main_layout = QVBoxLayout()
        self.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(8, 8, 8, 8)
        self.main_layout.setSpacing(8)

        self.setFixedSize(330, 90)
        if selected == True :
            self.setStyleSheet("background-color: rgba(0, 0, 0, 0.2); border-radius: 8px")
        else:
            self.setStyleSheet("background-color: transparent;")
        
        self.data = get_weather(city_name)
        
        temp = int(self.data["main"]["temp"])
        temp_max = int(self.data["main"]["temp_max"])
        temp_min = int(self.data["main"]["temp_min"])
        description = self.data["weather"][0]["description"].capitalize()

        tz = timezone(timedelta(seconds=self.data["timezone"]))
        now = datetime.now(tz)
        time = now.strftime("%H:%M")

        self.up_frame = QFrame()
        self.up_frame.setStyleSheet("background-color: transparent;")

        self.up_frame.setFixedSize(314, 52)
        
        self.up_layout = QHBoxLayout()
        self.up_frame.setLayout(self.up_layout)
        self.up_layout.setContentsMargins(0, 0, 0, 0)

        self.name_time_frame = QFrame()

        self.name_time_layout = QVBoxLayout()
        self.name_time_frame.setLayout(self.name_time_layout)
        self.name_time_layout.setContentsMargins(0, 0, 0, 0)
        
        self.label_name = QLabel(city_name)
        self.label_name.setStyleSheet("font-size: 24px; font-weight: 500; color: white;")
        self.name_time_layout.addWidget(self.label_name)

        self.label_time = QLabel(time)
        self.label_time.setStyleSheet("font-size: 12px; font-weight: 500; color: rgba(255, 255, 255, 0.8);")
        self.name_time_layout.addWidget(self.label_time)
        
        self.up_layout.addWidget(self.name_time_frame)

        self.up_layout.addStretch()

        self.label_temp = QLabel(f'{temp}°')
        self.label_temp.setStyleSheet("font-size: 44px; font-weight: 500; color: rgba(255, 255, 255, 0.8)")
        self.up_layout.addWidget(self.label_temp)

        self.down_frame = QFrame()
        self.down_frame.setStyleSheet("background-color: transparent;")
        self.down_frame.setFixedSize(314, 14)

        self.down_layout = QHBoxLayout()
        self.down_frame.setLayout(self.down_layout)
        self.down_layout.setContentsMargins(0, 0, 0, 0)

        self.label_description = QLabel(description)
        self.label_description.setStyleSheet("font-size: 12px; font-weight: 500; color: rgba(255, 255, 255, 0.8);")
        self.down_layout.addWidget(self.label_description)

        self.down_layout.addStretch()

        self.label_max_min_temp = QLabel(f'Макс.:{temp_max}°, мін.:{temp_min}°')
        self.label_max_min_temp.setStyleSheet("font-size: 12px; font-weight: 500; color: rgba(255, 255, 255, 0.8)")
        self.down_layout.addWidget(self.label_max_min_temp)

        self.main_layout.addWidget(self.up_frame)
        self.main_layout.addWidget(self.down_frame)


"""
    лейаут.addStretch() - додає до лейауту порожній елемент ( відступ, який займає весь вільний простір)

    Для роботи з датою та часом -> бібліотека datetime
    tz = timezone(timedelta(seconds=3600)) - створює часовий пояс +1 година
    time = datetime.now(tz).strftime("%H:%M") - отримує поточний час у форматі "18:55"

    Щоб задати шрифт для всієї програми:
        from PyQt6.QtGui import QFont
        app.setFont(QFont("Назва"))
"""
