from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt
from .current_weather import *
from .current_time import *
from .forecast import *
from .graphic import *

class Content(QFrame):
    def __init__(self):
        super().__init__()
        self.setStyleSheet("background-color: transparent")
        self.setFixedSize(828, 800)

        self.main_layout = QVBoxLayout()
        self.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(20, 20, 20, 20)
        self.main_layout.setSpacing(20)
        self.main_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.header_frame = QFrame()
        self.header_frame.setFixedSize(788, 36)
        self.main_layout.addWidget(self.header_frame)

        self.current_frame = QFrame()
        self.current_frame.setFixedSize(788, 303)
        
        self.current_layout = QHBoxLayout()
        self.current_frame.setLayout(self.current_layout)
        self.current_layout.setContentsMargins(0, 0, 0, 0)
        self.current_layout.setSpacing(10)
        self.main_layout.addWidget(self.current_frame)

        self.current_weather = CurrentWeather("Дніпро")
        self.current_layout.addWidget(self.current_weather)

        self.current_time = CurrentTime("Дніпро")
        self.current_layout.addWidget(self.current_time)
        
        self.forecast = Forecast("Дніпро")
        self.main_layout.addWidget(self.forecast)
        
        self.graphic = Graphic("Дніпро")
        self.main_layout.addWidget(self.graphic)