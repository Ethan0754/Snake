from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPainter, QBrush
from PyQt5.QtWidgets import QWidget


class Snake:
    def __init__(self):
        self.snake_pos = [[150, 150]]

    def draw(self, painter):
        brush = QBrush(Qt.green, Qt.SolidPattern)
        painter.setBrush(brush)
        for snake in self.snake_pos:
            painter.drawRect(snake[0], snake[1], 50, 50)
        return self.snake_pos


    def update_snake_pos(self, direction):
        first_snake_pos = self.snake_pos[0]
        next_body_pos = [0, 0]
        if direction == "RIGHT":
            next_body_pos[0] = first_snake_pos[0] + 50
            next_body_pos[1] = first_snake_pos[1]
        elif direction == "LEFT":
            next_body_pos[0] = first_snake_pos[0] - 50
            next_body_pos[1] = first_snake_pos[1]
        elif direction == "UP":
            next_body_pos[1] = first_snake_pos[1] - 50
            next_body_pos[0] = first_snake_pos[0]
        elif direction == "DOWN":
            next_body_pos[1] = first_snake_pos[1] + 50
            next_body_pos[0] = first_snake_pos[0]
        self.snake_pos.insert(0, next_body_pos)
        self.snake_pos.pop()

    def increment_snake(self, direction):
        first_snake_pos = self.snake_pos[0]
        next_body_pos = [0, 0]
        if direction == "RIGHT":
            next_body_pos[0] = first_snake_pos[0] + 50
            next_body_pos[1] = first_snake_pos[1]
        elif direction == "LEFT":
            next_body_pos[0] = first_snake_pos[0] - 50
            next_body_pos[1] = first_snake_pos[1]
        elif direction == "UP":
            next_body_pos[1] = first_snake_pos[1] - 50
            next_body_pos[0] = first_snake_pos[0]
        elif direction == "DOWN":
            next_body_pos[1] = first_snake_pos[1] + 50
            next_body_pos[0] = first_snake_pos[0]
        self.snake_pos.insert(0, next_body_pos)