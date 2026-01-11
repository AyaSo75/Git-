import sys
import random
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *


class DrawingWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(600, 400)
        self.circles = []

    def add_circle(self):
        diameter = random.randint(20, 100)

        x = random.randint(0, max(0, self.width() - diameter))
        y = random.randint(0, max(0, self.height() - diameter))

        color = QColor(random.randint(0, 255),
                       random.randint(0, 255),
                       random.randint(0, 255))

        self.circles.append({'x': x, 'y': y, 'diameter': diameter, 'color': color})
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        for circle in self.circles:
            painter.setPen(QPen(QColor(0, 0, 0, 0), 2))
            painter.setBrush(circle['color'])

            painter.drawEllipse(circle['x'], circle['y'], circle['diameter'], circle['diameter'])


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("Случайные окружности")
        self.setGeometry(500, 200, 800, 600)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)

        self.drawing_widget = DrawingWidget()
        main_layout.addWidget(self.drawing_widget)

        button_layout = QHBoxLayout()
        button_layout.addStretch()

        self.add_button = QPushButton("Добавить окружность")
        self.add_button.setMinimumSize(150, 40)
        self.add_button.clicked.connect(self.drawing_widget.add_circle)
        button_layout.addWidget(self.add_button)

        button_layout.addStretch()
        main_layout.addLayout(button_layout)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())