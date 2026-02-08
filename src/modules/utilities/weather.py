"""
Weather Module
Local weather forecast for SINAUHUB
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class WeatherApp(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        
        # Main Display
        main_card = QFrame()
        main_card.setStyleSheet("background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #4facfe, stop:1 #00f2fe); border-radius: 30px;")
        main_layout = QVBoxLayout(main_card)
        main_layout.setAlignment(Qt.AlignCenter)
        
        city = QLabel("Surakarta")
        city.setStyleSheet("color: white; font-size: 32px; font-weight: bold;")
        main_layout.addWidget(city)
        
        icon = QLabel("☀️")
        icon.setStyleSheet("font-size: 80px; margin: 20px 0;")
        main_layout.addWidget(icon)
        
        temp = QLabel("32°C")
        temp.setStyleSheet("color: white; font-size: 64px; font-weight: bold;")
        main_layout.addWidget(temp)
        
        desc = QLabel("Cerah Berawan")
        desc.setStyleSheet("color: white; font-size: 18px;")
        main_layout.addWidget(desc)
        
        layout.addWidget(main_card)
        
        # Forecast Row
        forecast = QHBoxLayout()
        forecast.setSpacing(15)
        for day in ["Sen", "Sel", "Rab", "Kam", "Jum"]:
            day_box = QFrame()
            day_box.setFixedHeight(100)
            day_box.setStyleSheet("background: rgba(255, 255, 255, 0.1); border-radius: 15px;")
            d_layout = QVBoxLayout(day_box)
            d_layout.addWidget(QLabel(day), alignment=Qt.AlignCenter)
            icon_sm = QLabel("⛅")
            icon_sm.setStyleSheet("font-size: 20px;")
            d_layout.addWidget(icon_sm, alignment=Qt.AlignCenter)
            d_layout.addWidget(QLabel("30°C"), alignment=Qt.AlignCenter)
            forecast.addWidget(day_box)
            
        layout.addLayout(forecast)
