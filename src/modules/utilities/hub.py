"""
Utilities Hub Module
Central hub for all local productivity tools
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QFrame, QScrollArea, QPushButton, QGridLayout)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QColor
from src.utils.visuals import FluidBackgroundWidget
from src.modules.utilities.calculator import Calculator
from src.modules.utilities.calendar import CalendarApp
from src.modules.utilities.time_tools import TimeTools
from src.modules.utilities.weather import WeatherApp
from src.modules.utilities.maps import MapsApp
from src.modules.utilities.paint import PaintApp
from src.modules.utilities.notepad import NotepadApp

class UtilCard(QFrame):
    """Card for each utility in the hub"""
    def __init__(self, title, desc, icon_text, callback, parent=None):
        super().__init__(parent)
        self.callback = callback
        self.setObjectName("utilCard")
        self.setFixedSize(220, 240)
        self.setStyleSheet("""
            QFrame#utilCard {
                background-color: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 20px;
            }
            QFrame#utilCard:hover {
                background-color: rgba(0, 120, 212, 0.1);
                border: 1px solid rgba(0, 120, 212, 0.5);
            }
        """)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 25, 20, 20)
        
        icon_label = QLabel(icon_text)
        icon_label.setStyleSheet("font-size: 48px; margin-bottom: 10px; background: transparent;")
        icon_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(icon_label)
        
        self.title_label = QLabel(title)
        self.title_label.setStyleSheet("color: white; font-weight: bold; font-size: 16px;")
        self.title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.title_label)
        
        self.desc_label = QLabel(desc)
        self.desc_label.setWordWrap(True)
        self.desc_label.setAlignment(Qt.AlignCenter)
        self.desc_label.setStyleSheet("color: white; font-size: 11px;")
        layout.addWidget(self.desc_label)
        
        layout.addStretch()
        
        launch_btn = QPushButton("Buka Aplikasi")
        launch_btn.setCursor(Qt.PointingHandCursor)
        launch_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078d4;
                color: white;
                border-radius: 10px;
                padding: 10px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0086f1;
            }
        """)
        launch_btn.clicked.connect(self.callback)
        layout.addWidget(launch_btn)

    def update_theme(self, theme):
        if theme == "light":
            bg = "rgba(0, 0, 0, 0.05)"
            border = "rgba(0, 0, 0, 0.1)"
            h_bg = "rgba(0, 120, 212, 0.08)"
            h_border = "rgba(0, 120, 212, 0.4)"
            t_color = "black"
            d_color = "black"
        else:
            bg = "rgba(255, 255, 255, 0.05)"
            border = "rgba(255, 255, 255, 0.1)"
            h_bg = "rgba(0, 120, 212, 0.1)"
            h_border = "rgba(0, 120, 212, 0.5)"
            t_color = "white"
            d_color = "white"

        self.setStyleSheet(f"""
            QFrame#utilCard {{
                background-color: {bg};
                border: 1px solid {border};
                border-radius: 20px;
            }}
            QFrame#utilCard:hover {{
                background-color: {h_bg};
                border: 1px solid {h_border};
            }}
        """)
        self.title_label.setStyleSheet(f"color: {t_color}; font-weight: bold; font-size: 16px;")
        self.desc_label.setStyleSheet(f"color: {d_color}; font-size: 11px;")

class UtilitiesHub(QWidget):
    """Utilities Hub for SINAUHUB"""
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.setup_ui()
    
    def setup_ui(self):
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        # Background
        self.bg = FluidBackgroundWidget(self, blob_count=6)
        self.main_layout.addWidget(self.bg)
        
        # Content Container
        self.container = QVBoxLayout(self.bg)
        self.container.setContentsMargins(40, 40, 40, 40)
        self.container.setSpacing(30)
        
        # Header
        header = QVBoxLayout()
        self.title_label = QLabel("Utilities Hub")
        self.title_label.setStyleSheet("color: white; font-size: 32px; font-weight: bold;")
        header.addWidget(self.title_label)
        
        self.subtitle_label = QLabel("Kumpulan alat produktivitas lokal untuk membantumu belajar dan berkarya.")
        self.subtitle_label.setStyleSheet("color: white; font-size: 14px;")
        header.addWidget(self.subtitle_label)
        self.container.addLayout(header)
        
        # Scroll Area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("background: transparent;")
        
        scroll_content = QWidget()
        scroll_content.setStyleSheet("background: transparent;")
        self.grid_layout = QGridLayout(scroll_content)
        self.grid_layout.setSpacing(25)
        self.grid_layout.setContentsMargins(0, 0, 0, 0)
        
        self.utils = [
            ("Kalkulator", "Hitung cepat dengan kalkulator intuitif.", "📟", self.launch_calculator),
            ("Kalender", "Atur jadwal dan lihat hari libur sekolah.", "📅", self.launch_calendar),
            ("Waktu & Dunia", "Stopwatch, Timer, Alaram, dan Jam Dunia.", "⏱️", self.launch_time),
            ("Cuaca Lokal", "Pantau perkiraan cuaca di sekitarmu.", "⛅", self.launch_weather),
            ("Peta Indonesia", "Pelajari geografi dengan peta interaktif.", "🗺️", self.launch_maps),
            ("Paint & Draw", "Ekspresikan kreativitasmu dalam gambar digital.", "🎨", self.launch_paint),
            ("Notepad", "Catat ide dan tugas sekolah dengan mudah.", "📝", self.launch_notepad)
        ]
        
        self.cards = []
        for i, (name, desc, icon, callback) in enumerate(self.utils):
            card = UtilCard(name, desc, icon, callback)
            self.grid_layout.addWidget(card, i // 4, i % 4)
            self.cards.append(card)
            
        self.grid_layout.setRowStretch(self.grid_layout.rowCount(), 1)
        
        scroll.setWidget(scroll_content)
        self.container.addWidget(scroll)

    def launch_calculator(self):
        cal = Calculator()
        self.main_window.launch_game(cal, "Kalkulator")

    def launch_calendar(self):
        self.main_window.launch_game(CalendarApp(), "Kalender")

    def launch_time(self):
        self.main_window.launch_game(TimeTools(), "Waktu & Dunia")

    def launch_weather(self):
        self.main_window.launch_game(WeatherApp(), "Cuaca Lokal")

    def launch_maps(self):
        self.main_window.launch_game(MapsApp(), "Peta Indonesia")

    def launch_paint(self):
        self.main_window.launch_game(PaintApp(), "Paint & Draw")

    def launch_notepad(self):
        self.main_window.launch_game(NotepadApp(), "Notepad")

    def update_theme(self, theme):
        if theme == "light":
            self.bg.bg_color = QColor(240, 240, 245)
            self.title_label.setStyleSheet("color: black; font-size: 32px; font-weight: bold;")
            self.subtitle_label.setStyleSheet("color: black; font-size: 14px;")
        else:
            self.bg.bg_color = QColor(10, 15, 30)
            self.title_label.setStyleSheet("color: white; font-size: 32px; font-weight: bold;")
            self.subtitle_label.setStyleSheet("color: white; font-size: 14px;")
            
        for card in self.cards:
            card.update_theme(theme)
