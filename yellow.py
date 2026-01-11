import sys
import random
from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget
from PyQt6.QtGui import QPainter, QColor, QPen


class DrawingWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.circles = []

    def add_circle(self):
        diameter = random.randint(20, 100)

        x = random.randint(0, self.width() - diameter)
        y = random.randint(0, self.height() - diameter)

        self.circles.append({'x': x, 'y': y, 'diameter': diameter})

        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)

        painter.setPen(QPen(QColor(255, 255, 0), 2))
        painter.setBrush(QColor(255, 255, 0))

        for circle in self.circles:
            painter.drawEllipse(circle['x'], circle['y'], circle['diameter'], circle['diameter'])


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        uic.loadUi('UI.ui', self)
        self.drawing_widget = DrawingWidget()

        layout = self.verticalLayout
        layout.replaceWidget(self.drawingArea, self.drawing_widget)

        self.drawingArea.deleteLater()

        self.addCircleButton.clicked.connect(self.drawing_widget.add_circle)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())