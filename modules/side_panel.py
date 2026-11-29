from PyQt6.QtWidgets import *
from .city import City

list_city = ["Dnipro", "Kyiv", "London", "Madrid"]
class SidePanel(QFrame):
    def __init__(self):
        super().__init__()
        
        self.main_layout = QVBoxLayout()
        self.main_layout.setSpacing(20)
        self.main_layout.setContentsMargins(20, 20, 20, 20)
        self.setLayout(self.main_layout)
        
        self.setStyleSheet('background-color: rgba(0, 0, 0, 0.4)')
        self.setFixedWidth(370)
        for city in list_city:
            city_element = City(city)
            self.main_layout.addWidget(city_element)