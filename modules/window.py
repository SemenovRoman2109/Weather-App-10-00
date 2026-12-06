from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt
from .side_panel import SidePanel
from .main_content import Content
class Window(QMainWindow):
    def __init__(self, width: int,  height: int, color: str, name: str):
        QMainWindow.__init__(self)
        self.WIDTH = width
        self.HEIGHT = height
        self.COLOR = color
        self.NAME = name

        self.setWindowTitle(self.NAME)
        self.setGeometry(0, 0, self.WIDTH, self.HEIGHT)
        self.setStyleSheet(f"background-color: {self.COLOR}")
        
        self.main_frame = QFrame()
        self.main_layout = QHBoxLayout()
        self.main_frame.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        self.main_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
        
        self.setCentralWidget(self.main_frame)
        
        self.side_panel = SidePanel()
        self.main_layout.addWidget(self.side_panel)
        
        self.content = Content()
        self.main_layout.addWidget(self.content)
window = Window(1200, 800, "qlineargradient(x1: 0, y1: 1, x2: 1, y2: 0, stop: 0 #87CEFA, stop: 1 #FFDF56)", "Weather")
