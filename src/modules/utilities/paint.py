"""
Paint Module
A simple drawing canvas for SINAUHUB
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QFrame, QColorDialog)
from PyQt5.QtCore import Qt, QPoint
from PyQt5.QtGui import QPainter, QPen, QColor, QImage

class Canvas(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WA_StaticContents)
        self.drawing = False
        self.lastPoint = QPoint()
        self.brushColor = Qt.white
        self.brushSize = 5
        self.image = QImage(1200, 800, QImage.Format_RGB32)
        self.image.fill(QColor("#1a1f33"))

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.drawImage(0, 0, self.image)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drawing = True
            self.lastPoint = event.pos()

    def mouseMoveEvent(self, event):
        if (event.buttons() & Qt.LeftButton) and self.drawing:
            painter = QPainter(self.image)
            painter.setPen(QPen(self.brushColor, self.brushSize, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
            painter.drawLine(self.lastPoint, event.pos())
            self.lastPoint = event.pos()
            self.update()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drawing = False

    def clear(self):
        self.image.fill(QColor("#1a1f33"))
        self.update()

class PaintApp(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        
        self.canvas = Canvas()
        layout.addWidget(self.canvas)
        
        toolbar = QHBoxLayout()
        clear_btn = QPushButton("Hapus Semua")
        clear_btn.clicked.connect(self.canvas.clear)
        toolbar.addWidget(clear_btn)
        
        color_btn = QPushButton("Pilih Warna")
        color_btn.clicked.connect(self.change_color)
        toolbar.addWidget(color_btn)
        
        for b in [clear_btn, color_btn]:
            b.setStyleSheet("background: #0078d4; color: white; border-radius: 10px; padding: 10px; font-weight: bold;")
            
        layout.addLayout(toolbar)

    def change_color(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.canvas.brushColor = color
