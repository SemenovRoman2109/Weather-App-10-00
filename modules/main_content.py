from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt
from .current_weather import *
class Content(QFrame):
    def __init__(self):
        super().__init__()
        self.main_layout = QVBoxLayout()
        self.setLayout(self.main_layout)
        self.setStyleSheet("background-color: transparent")
        self.main_layout.setContentsMargins(20, 20, 20, 20)
        self.main_layout.setSpacing(20)
        self.main_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.current_weather = CurrentWeather("Дніпро")
        self.main_layout.addWidget(self.current_weather)
        self.setFixedSize(828,800)