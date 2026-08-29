import random

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QBrush


class Apple:
    def __init__(self):
        self.apple_pos = [50, 50]

    def draw(self, painter):
        brush = QBrush(Qt.red, Qt.SolidPattern)
        painter.setBrush(brush)
        painter.drawRect(self.apple_pos[0], self.apple_pos[1], 50, 50)
        return self.apple_pos


    def create_apple(self):
        x = random.randrange(0, 19)
        y = random.randrange(0, 19)
        self.apple_pos = [x*50, y*50]
