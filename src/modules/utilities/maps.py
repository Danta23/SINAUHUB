"""
Maps Module
Stylized Map of Indonesia for SINAUHUB
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QFrame)
from PyQt5.QtCore import Qt, QRectF
from PyQt5.QtGui import QPainter, QBrush, QColor, QPen

class IndonesiaMap(QWidget):
    """Custom Painted Stylized Map of Indonesia"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(600, 300)
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Ocean Background
        painter.fillRect(self.rect(), QColor("#1a1f33"))
        
        # Island Colors
        island_color = QColor("#2ecc71")
        pen = QPen(QColor("#27ae60"), 2)
        painter.setPen(pen)
        painter.setBrush(QBrush(island_color))
        
        # Simplified Shapes for Indonesian Islands
        # (Relative coordinates)
        w, h = self.width(), self.height()
        
        # Sumatra
        painter.drawEllipse(QRectF(w*0.05, h*0.2, w*0.15, h*0.5))
        # Java
        painter.drawEllipse(QRectF(w*0.25, h*0.7, w*0.2, h*0.1))
        # Kalimantan
        painter.drawEllipse(QRectF(w*0.3, h*0.2, w*0.2, h*0.35))
        # Sulawesi
        painter.drawEllipse(QRectF(w*0.55, h*0.3, w*0.1, h*0.3))
        # Bali/Nusa Tenggara
        painter.drawEllipse(QRectF(w*0.46, h*0.75, w*0.15, h*0.05))
        # Papua
        painter.drawEllipse(QRectF(w*0.75, h*0.4, w*0.2, h*0.3))
        
        # Labels
        painter.setPen(Qt.white)
        painter.drawText(int(w*0.1), int(h*0.45), "Sumatra")
        painter.drawText(int(w*0.3), int(h*0.8), "Jawa")
        painter.drawText(int(w*0.35), int(h*0.4), "Kalimantan")
        painter.drawText(int(w*0.55), int(h*0.5), "Sulawesi")
        painter.drawText(int(w*0.85), int(h*0.55), "Papua")

class MapsApp(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        header = QLabel("Peta Nusantara")
        header.setStyleSheet("color: white; font-size: 20px; font-weight: bold;")
        layout.addWidget(header)
        
        self.map_view = IndonesiaMap()
        layout.addWidget(self.map_view)
        
        desc = QLabel("Jelajahi keanekaragaman pulau-pulau di Indonesia.")
        desc.setStyleSheet("color: rgba(255,255,255,0.5);")
        layout.addWidget(desc)
