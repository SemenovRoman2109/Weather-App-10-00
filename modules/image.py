from PyQt6.QtWidgets import *
import os
from PIL import Image
from PIL.ImageQt import ImageQt
from PyQt6.QtGui import QPixmap, QImage

class MyImage(QLabel):
    def __init__(self, name, width, height):
        super().__init__()

        path = os.path.abspath(os.path.join(__file__, "..", "..", "images", name))
        image = Image.open(path)
        qt_image = ImageQt(image)
        pixmap = QPixmap(QImage(qt_image))
        pixmap = pixmap.scaled(width, height)

        self.setFixedSize(width, height)
        self.setPixmap(pixmap)