import sys

from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPainter
from PyQt5.QtWidgets import QApplication, QMainWindow

from game.apple import Apple
from game.snake import Snake


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Snake")
        self.resize(1000, 1000)
        self.setStyleSheet("background-color:white")

        self.score = 0
        self.snake = Snake()
        self.apple = Apple()
        self.direction = "RIGHT"

        self.timer = QTimer()
        self.timer.timeout.connect(self.game_loop)
        self.timer.start(200)

    def game_loop(self):
        """
        Handles the game loop

        :return:
        """
        self.snake.update_snake_pos(self.direction)
        self.check_intersection()
        self.update()

    def paintEvent(self, event):
        """
        Overrides the paintEvent method

        :param event:
        :return:
        """

        painter = QPainter(self)

        self.snake.draw(painter)
        self.apple.draw(painter)

    def keyPressEvent(self, event):
        key = event.key()

        # Check for arrow keys or WASD, and prevent reversing into yourself
        if (key == Qt.Key_Left or key == Qt.Key_A) and self.direction != "RIGHT":
            self.direction = "LEFT"
            print("Going Left")

        elif (key == Qt.Key_Right or key == Qt.Key_D) and self.direction != "LEFT":
            self.direction = "RIGHT"
            print("Going Right")

        elif (key == Qt.Key_Up or key == Qt.Key_W) and self.direction != "DOWN":
            self.direction = "UP"
            print("Going Up")

        elif (key == Qt.Key_Down or key == Qt.Key_S) and self.direction != "UP":
            self.direction = "DOWN"
            print("Going Down")

    def check_intersection(self):
        if self.snake.snake_pos[0] == self.apple.apple_pos:
            self.apple.create_apple()
            self.snake.increment_snake(self.direction)
            self.score += 1
            print(self.score)

if __name__ == "__main__":
    qapp = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    qapp.exec_()

