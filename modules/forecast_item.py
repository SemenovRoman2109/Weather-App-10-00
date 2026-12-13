from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt
from .weather_api import *
from .image import MyImage
from datetime import *
from PyQt6.QtSvgWidgets import QSvgWidget

class ForecastItem(QFrame):
    def __init__(self, time, icon, temp):
        super().__init__()
        self.main_layout = QVBoxLayout()
        self.setLayout(self.main_layout)
        
        self.setStyleSheet("background-color: transparent")
        self.setFixedSize(45, 82)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(10)
        self.main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.label_time = QLabel(time)
        self.label_time.setStyleSheet("font-size: 16px; font-weight: 500; color: rgba(255, 255, 255, 1)")
        self.main_layout.addWidget(self.label_time)
        path = os.path.abspath(os.path.join(__file__, "..", "..", "images", "dark_icons", f"{icon}.svg"))
        self.image = QSvgWidget(path)
        self.image.setFixedSize(24, 24)
        self.main_layout.addWidget(self.image)
        self.label_temp = QLabel(f'{temp}°')
        self.label_temp.setStyleSheet("font-size: 16px; font-weight: 500; color: rgba(255, 255, 255, 1)")
        self.main_layout.addWidget(self.label_temp)