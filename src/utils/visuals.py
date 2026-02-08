"""
Premium Visual Utilities Module
Provides advanced visual effects like Fluid Dynamic Backgrounds
"""

import random
import math
from PyQt5.QtWidgets import QWidget
from PyQt5.QtCore import Qt, QTimer, QPoint, QRect
from PyQt5.QtGui import QPainter, QRadialGradient, QColor, QBrush, QImage

class FluidBlob:
    """Represents a single moving gradient blob"""
    def __init__(self, canvas_width, canvas_height, color_palette=None):
        self.width = canvas_width
        self.height = canvas_height
        self.color_palette = color_palette or [
            QColor(106, 0, 255),  # Deep Purple
            QColor(0, 150, 255),  # Bright Blue
            QColor(255, 0, 150),  # Pinkish
            QColor(0, 255, 200),  # Teal
            QColor(80, 0, 150)    # Dark Indigo
        ]
        self.reset()
        # Randomize initial position
        self.x = random.uniform(0, canvas_width)
        self.y = random.uniform(0, canvas_height)

    def reset(self):
        self.radius = random.uniform(200, 500)
        self.speed_x = random.uniform(-1.5, 1.5)
        self.speed_y = random.uniform(-1.5, 1.5)
        self.opacity = random.uniform(0.1, 0.3)
        
        # Select from color palette
        self.color = random.choice(self.color_palette)

    def move(self):
        self.x += self.speed_x
        self.y += self.speed_y

        # Bounce or wrap logic
        if self.x < -self.radius: self.x = self.width + self.radius
        if self.x > self.width + self.radius: self.x = -self.radius
        if self.y < -self.radius: self.y = self.height + self.radius
        if self.y > self.height + self.radius: self.y = -self.radius

class FluidBackgroundWidget(QWidget):
    """Animated background with blurred gradient blobs"""
    def __init__(self, parent=None, blob_count=6, theme='dark'):
        super().__init__(parent)
        self.blobs = []
        self.blob_count = blob_count
        self.last_width = 0
        self.last_height = 0
        self.theme = theme
        
        # Color palettes for themes
        self.dark_colors = [
            QColor(106, 0, 255),  # Deep Purple
            QColor(0, 150, 255),  # Bright Blue
            QColor(255, 0, 150),  # Pinkish
            QColor(0, 255, 200),  # Teal
            QColor(80, 0, 150)    # Dark Indigo
        ]
        
        self.light_colors = [
            QColor(100, 180, 255),  # Light Blue
            QColor(150, 100, 255),  # Light Purple
            QColor(255, 150, 200),  # Light Pink
            QColor(100, 200, 200),  # Light Teal
            QColor(200, 150, 255)   # Light Purple-blue
        ]
        
        # Set initial background and blob colors
        self.set_theme(theme)
        
        # Animation timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_animation)
        # Timer started in showEvent to save resources

    def set_theme(self, theme: str):
        """Set theme and update colors"""
        self.theme = theme
        
        if theme == 'dark':
            self.bg_color = QColor(10, 15, 30)  # Deep Navy
            self.current_colors = self.dark_colors
        else:
            self.bg_color = QColor(245, 245, 250)  # Light gray-white
            self.current_colors = self.light_colors
        
        # Update existing blobs with new color palette
        for blob in self.blobs:
            blob.color_palette = self.current_colors
            blob.color = random.choice(self.current_colors)
        
        self.update()

    def setup_blobs(self):
        if self.width() > 0 and self.height() > 0:
            self.blobs = [FluidBlob(self.width(), self.height(), self.current_colors) 
                         for _ in range(self.blob_count)]
            self.last_width = self.width()
            self.last_height = self.height()

    def update_animation(self):
        if not self.blobs:
            self.setup_blobs()
            return

        for blob in self.blobs:
            blob.move()
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Draw solid background
        painter.fillRect(self.rect(), self.bg_color)
        
        # Set additive blending / transparency for blobs
        for blob in self.blobs:
            gradient = QRadialGradient(QPoint(int(blob.x), int(blob.y)), blob.radius)
            
            # Create a fading color
            c = QColor(blob.color)
            c.setAlphaF(blob.opacity)
            
            gradient.setColorAt(0, c)
            gradient.setColorAt(1, Qt.transparent)
            
            painter.setBrush(QBrush(gradient))
            painter.setPen(Qt.NoPen)
            painter.drawEllipse(int(blob.x - blob.radius), int(blob.y - blob.radius), 
                               int(blob.radius * 2), int(blob.radius * 2))

    def resizeEvent(self, event):
        super().resizeEvent(event)
        # Update blob canvas constraints on resize
        for blob in self.blobs:
            blob.width = self.width()
            blob.height = self.height()

    def showEvent(self, event):
        super().showEvent(event)
        if not self.timer.isActive():
            self.timer.start(50) # Reduced to 20 FPS for performance

    def hideEvent(self, event):
        super().hideEvent(event)
        if self.timer.isActive():
            self.timer.stop()
