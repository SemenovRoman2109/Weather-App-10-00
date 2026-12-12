from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt
from .weather_api import *
from .image import MyImage
from datetime import *

weekday_list = ["Понеділок", "Вівторок", "Середа", "Четвер", "П'ятниця", "Субота", "Неділя"]

class CurrentTime(QFrame):
    def __init__(self, city_name):
        super().__init__()
        self.main_layout = QVBoxLayout()
        self.setLayout(self.main_layout)
        
        self.setStyleSheet("background-color: rgba(0, 0, 0, 0.2); border-radius: 10px")
        self.main_layout.setContentsMargins(16, 16, 16, 16)
        self.main_layout.setSpacing(16)
        self.main_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.setFixedSize(390,303)
        
        self.today_frame = QFrame()
        self.today_frame.setStyleSheet("background-color: transparent")
        self.today_layout = QVBoxLayout()
        self.today_frame.setLayout(self.today_layout)
        
        self.today_layout.setContentsMargins(0, 0, 0, 0)
        self.today_frame.setFixedSize(358,27)
        self.today_layout.setSpacing(16//2)
        self.main_layout.addWidget(self.today_frame)
        self.today_text = QLabel(text = "Сьогодні")
        self.today_text.setStyleSheet("font-size: 16px; font-weight: 500; color: rgba(255, 255, 255, 1)")
        self.today_layout.addWidget(self.today_text)
        
        self.line = QFrame()
        self.line.setFixedSize(358, 1)
        self.line.setStyleSheet("background-color: rgba(255, 255, 255, 0.2)")
        self.today_layout.addWidget(self.line)
        
        self.data = get_weather(city_name)

        tz = timezone(timedelta(seconds=self.data["timezone"]))
        now = datetime.now(tz)
        time = now.strftime("%H:%M")
        date = now.strftime("%d.%m.%Y")
        weekday = weekday_list[now.weekday()]

        self.date_frame = QFrame()
        self.date_frame.setStyleSheet("background-color: transparent")
        self.date_frame.setFixedHeight(44)
        self.main_layout.addWidget(self.date_frame)
        self.date_layout = QHBoxLayout()
        self.date_layout.setContentsMargins(0, 0, 0, 0)
        self.date_frame.setLayout(self.date_layout)

        self.weekday_label = QLabel(weekday)
        self.weekday_label.setStyleSheet("font-size: 24px; font-weight: 500; color: white;")
        self.date_layout.addWidget(self.weekday_label)
        
        self.date_layout.addStretch()

        self.date_label = QLabel(date)
        self.date_label.setStyleSheet("font-size: 24px; font-weight: 500; color: white;")
        self.date_layout.addWidget(self.date_label)

        self.time_frame = QFrame()
        self.time_frame.setStyleSheet("background-color: transparent")
        self.time_frame.setFixedSize(168, 168)
        self.main_layout.addWidget(self.time_frame, alignment=Qt.AlignmentFlag.AlignCenter)
        self.time_layout = QGridLayout()
        self.time_layout.setContentsMargins(0, 0, 0, 0)
        self.time_frame.setLayout(self.time_layout)

        self.time_image = MyImage("clock.png", 168, 168)
        self.time_layout.addWidget(self.time_image, 0, 0)

        self.time_label = QLabel(time)
        self.time_label.setStyleSheet("font-size: 29px; font-weight: 500; color: white;")
        self.time_layout.addWidget(self.time_label, 0, 0, alignment=Qt.AlignmentFlag.AlignCenter)
"""

Щоб з поточного часу отримати дату:
    now = datetime.now(tz)
    date = now.strftime("%d.%m.%Y")

Щоб отримати номер дня тижня -> now.weekday()
(0 - Понеділок, 6 - Неділя)

"""