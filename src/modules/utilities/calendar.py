"""
Calendar Module
A full-page calendar for SINAUHUB
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QCalendarWidget, QLabel, QFrame)
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QFont

class CalendarApp(QWidget):
    """Local Calendar Application"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Header
        self.header = QLabel("Kalender Akademik")
        self.header.setStyleSheet("color: white; font-size: 24px; font-weight: bold; margin-bottom: 20px;")
        layout.addWidget(self.header)
        
        # Calendar Widget
        self.cal = QCalendarWidget()
        self.cal.setGridVisible(True)
        self.cal.setVerticalHeaderFormat(QCalendarWidget.NoVerticalHeader)
        # Initial dark mode styling - will be updated by update_theme
        self.cal.setStyleSheet("""
            QCalendarWidget {
                background-color: rgba(30, 30, 45, 0.9);
                color: white;
                border-radius: 15px;
                border: 1px solid rgba(255, 255, 255, 0.1);
            }
            QCalendarWidget QAbstractItemView:enabled {
                color: white;
                selection-background-color: #0078d4;
                selection-color: white;
            }
            QCalendarWidget QWidget#qt_calendar_navigationbar {
                background-color: #1a1f33;
                border-bottom: 1px solid rgba(255, 255, 255, 0.1);
            }
            QCalendarWidget QToolButton {
                color: white;
                font-weight: bold;
                border: none;
                border-radius: 5px;
                padding: 5px;
            }
            QCalendarWidget QToolButton:hover {
                background-color: rgba(255, 255, 255, 0.1);
            }
        """)
        
        layout.addWidget(self.cal)
        
        # Event Preview (Mock)
        self.info_box = QFrame()
        self.info_box.setFixedHeight(120)
        self.info_box.setStyleSheet("background: rgba(255, 255, 255, 0.05); border-radius: 15px; margin-top: 20px;")
        info_layout = QVBoxLayout(self.info_box)
        
        self.date_lbl = QLabel(QDate.currentDate().toString("dd MMMM yyyy"))
        self.date_lbl.setStyleSheet("color: #ffcc00; font-weight: bold; font-size: 16px;")
        info_layout.addWidget(self.date_lbl)
        
        self.event_lbl = QLabel("Tidak ada agenda sekolah hari ini.")
        self.event_lbl.setStyleSheet("color: rgba(255, 255, 255, 0.6);")
        info_layout.addWidget(self.event_lbl)
        
        layout.addWidget(self.info_box)
        
        self.cal.clicked.connect(self.update_info)

    def update_info(self, date):
        self.date_lbl.setText(date.toString("dd MMMM yyyy"))
        # Simulating random events
        events = {
            10: "Rapat Guru & Komite",
            15: "Pengumpulan Tugas Akhir",
            17: "Hari Libur Nasional",
            25: "Simulasi Ujian Nasional"
        }
        day = date.day()
        self.event_lbl.setText(events.get(day, "Tidak ada agenda sekolah hari ini."))
    
    def update_theme(self, theme):
        """Update calendar theme"""
        if theme == "light":
            # Light mode colors
            self.header.setStyleSheet("color: black; font-size: 24px; font-weight: bold; margin-bottom: 20px;")
            self.cal.setStyleSheet("""
                QCalendarWidget {
                    background-color: #f5f5f5;
                    color: black;
                    border-radius: 15px;
                    border: 1px solid rgba(0, 0, 0, 0.1);
                }
                QCalendarWidget QAbstractItemView:enabled {
                    color: black;
                    selection-background-color: #0078d4;
                    selection-color: white;
                }
                QCalendarWidget QWidget#qt_calendar_navigationbar {
                    background-color: #e0e0e0;
                    border-bottom: 1px solid rgba(0, 0, 0, 0.1);
                }
                QCalendarWidget QToolButton {
                    color: black;
                    font-weight: bold;
                    border: none;
                    border-radius: 5px;
                    padding: 5px;
                }
                QCalendarWidget QToolButton:hover {
                    background-color: rgba(0, 0, 0, 0.1);
                }
            """)
            self.info_box.setStyleSheet("background: rgba(0, 0, 0, 0.05); border-radius: 15px; margin-top: 20px;")
            self.date_lbl.setStyleSheet("color: #0078d4; font-weight: bold; font-size: 16px;")
            self.event_lbl.setStyleSheet("color: rgba(0, 0, 0, 0.6);")
        else:
            # Dark mode colors
            self.header.setStyleSheet("color: white; font-size: 24px; font-weight: bold; margin-bottom: 20px;")
            self.cal.setStyleSheet("""
                QCalendarWidget {
                    background-color: rgba(30, 30, 45, 0.9);
                    color: white;
                    border-radius: 15px;
                    border: 1px solid rgba(255, 255, 255, 0.1);
                }
                QCalendarWidget QAbstractItemView:enabled {
                    color: white;
                    selection-background-color: #0078d4;
                    selection-color: white;
                }
                QCalendarWidget QWidget#qt_calendar_navigationbar {
                    background-color: #1a1f33;
                    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
                }
                QCalendarWidget QToolButton {
                    color: white;
                    font-weight: bold;
                    border: none;
                    border-radius: 5px;
                    padding: 5px;
                }
                QCalendarWidget QToolButton:hover {
                    background-color: rgba(255, 255, 255, 0.1);
                }
            """)
            self.info_box.setStyleSheet("background: rgba(255, 255, 255, 0.05); border-radius: 15px; margin-top: 20px;")
            self.date_lbl.setStyleSheet("color: #ffcc00; font-weight: bold; font-size: 16px;")
            self.event_lbl.setStyleSheet("color: rgba(255, 255, 255, 0.6);")
