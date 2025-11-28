import io
import sys

from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QWidget
from PyQt6.QtGui import QPainter, QColor
from PyQt6.QtCore import QPoint
from random import randint

template = """<?xml version="1.0" encoding="UTF-8"?>
<ui version="4.0">
 <class>MainWindow</class>
 <widget class="QMainWindow" name="MainWindow">
  <property name="geometry">
   <rect>
    <x>0</x>
    <y>0</y>
    <width>800</width>
    <height>600</height>
   </rect>
  </property>
  <property name="windowTitle">
   <string>MainWindow</string>
  </property>
  <widget class="QWidget" name="centralwidget">
   <widget class="QPushButton" name="pushButton">
    <property name="geometry">
     <rect>
      <x>300</x>
      <y>220</y>
      <width>131</width>
      <height>61</height>
     </rect>
    </property>
    <property name="text">
     <string>PushButton</string>
    </property>
   </widget>
  </widget>
  <widget class="QMenuBar" name="menubar">
   <property name="geometry">
    <rect>
     <x>0</x>
     <y>0</y>
     <width>800</width>
     <height>26</height>
    </rect>
   </property>
  </widget>
  <widget class="QStatusBar" name="statusbar"/>
 </widget>
 <resources/>
 <connections/>
</ui>
"""


class InterFace(QMainWindow):
    def __init__(self):
        super().__init__()
        self.resize(800, 600)

        self.circle_widget = Window1()
        self.setCentralWidget(self.circle_widget)

        btn = QPushButton('Рисовать круг', self.circle_widget)
        btn.resize(100, 100)
        btn.move(320, 200)
        btn.clicked.connect(self.circle_widget.run)


class Window1(QWidget):
    def __init__(self):
        super().__init__()
        self.a = False
        self.circles = []
        self.color = []

    def paintEvent(self, event):
        qp = QPainter(self)
        qp.begin(self)
        if self.a:
            self.d_g(qp)
            self.a = False
        k = 0
        for center, radius in self.circles:
            qp.setBrush(self.color[k])
            qp.drawEllipse(center, radius, radius)
            k += 1
        qp.end()

    def d_g(self, qp):
        x = randint(1, 100)
        self.circles.append((QPoint(randint(20, 700), randint(20, 700)), x))
        self.color.append(QColor(randint(0, 255), randint(0, 255), randint(0, 255)))
        self.update()

    def run(self):
        self.a = True
        self.update()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ex = InterFace()
    ex.show()
    sys.exit(app.exec())