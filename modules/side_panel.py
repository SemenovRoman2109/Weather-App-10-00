from PyQt6.QtWidgets import *
from .city import City
from PyQt6.QtCore import Qt

list_city = ["Дніпро", "Київ", "Братислава", "Варшава"]
class SidePanel(QFrame):
    def __init__(self):
        super().__init__()
        
        self.main_layout = QVBoxLayout()
        self.main_layout.setSpacing(10)
        self.main_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.main_layout.setContentsMargins(20, 20, 20, 20)
        self.setLayout(self.main_layout)
        
        self.setStyleSheet('background-color: rgba(0, 0, 0, 0.4)')
        self.setFixedWidth(370)
        for city in list_city:
            city_element = City(city, city == "Дніпро")
            self.main_layout.addWidget(city_element)