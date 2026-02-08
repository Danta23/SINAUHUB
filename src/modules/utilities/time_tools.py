"""
Time Tools Module
World Clock, Stopwatch, Timer, and Alarm
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFrame, QTabWidget, QLCDNumber)
from PyQt5.QtCore import Qt, QTimer, QTime, QDateTime

class StopwatchTab(QWidget):
    def __init__(self):
        super().__init__()
        self.time = QTime(0, 0)
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        self.lcd = QLCDNumber()
        self.lcd.setDigitCount(8)
        self.lcd.display("00:00:00")
        self.lcd.setMinimumHeight(150)
        self.lcd.setStyleSheet("color: #00d4ff; border: none;")
        layout.addWidget(self.lcd)
        
        btns = QHBoxLayout()
        self.start_btn = QPushButton("Mulai")
        self.reset_btn = QPushButton("Reset")
        for b in [self.start_btn, self.reset_btn]:
            b.setFixedHeight(50)
            b.setStyleSheet("background: rgba(255,255,255,0.1); color: white; border-radius: 10px; font-weight: bold;")
            btns.addWidget(b)
        layout.addLayout(btns)
        
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.start_btn.clicked.connect(self.toggle)
        self.reset_btn.clicked.connect(self.reset)
        
    def toggle(self):
        if self.timer.isActive():
            self.timer.stop()
            self.start_btn.setText("Mulai")
        else:
            self.timer.start(1000)
            self.start_btn.setText("Berhenti")
            
    def tick(self):
        self.time = self.time.addSecs(1)
        self.lcd.display(self.time.toString("HH:mm:ss"))
        
    def reset(self):
        self.timer.stop()
        self.time = QTime(0, 0)
        self.lcd.display("00:00:00")
        self.start_btn.setText("Mulai")

    def update_theme(self, theme):
        if theme == "light":
            self.lcd.setStyleSheet("color: black; border: none;")
            btn_style = "background: rgba(0,0,0,0.05); color: black; border-radius: 10px; font-weight: bold; border: 1px solid rgba(0,0,0,0.1);"
        else:
            self.lcd.setStyleSheet("color: #00d4ff; border: none;")
            btn_style = "background: rgba(255,255,255,0.1); color: white; border-radius: 10px; font-weight: bold;"
            
        self.start_btn.setStyleSheet(btn_style)
        self.reset_btn.setStyleSheet(btn_style)

class TimerTab(QWidget):
    def __init__(self):
        super().__init__()
        # Simplified timer logic
        layout = QVBoxLayout(self)
        self.display = QLabel("Fitur Timer Segera Hadir")
        self.display.setAlignment(Qt.AlignCenter)
        self.display.setStyleSheet("color: rgba(255,255,255,0.5);")
        layout.addWidget(self.display)

    def update_theme(self, theme):
        if theme == "light":
            self.display.setStyleSheet("color: rgba(0,0,0,0.5);")
        else:
            self.display.setStyleSheet("color: rgba(255,255,255,0.5);")

class WorldClockTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        zones = [("Jakarta", 0), ("London", -7), ("New York", -12), ("Tokyo", 2)]
        for city, offset in zones:
            row = QFrame()
            row.setStyleSheet("background: rgba(255,255,255,0.05); border-radius: 10px; padding: 10px;")
            r_layout = QHBoxLayout(row)
            r_layout.addWidget(QLabel(city))
            r_layout.addStretch()
            time_lbl = QLabel()
            time_lbl.setObjectName(f"clock_{city}")
            r_layout.addWidget(time_lbl)
            layout.addWidget(row)
            
        self.update_timer = QTimer(self)
        self.update_timer.timeout.connect(self.update_clocks)
        self.update_timer.start(1000)
        self.update_clocks()
        
    def update_clocks(self):
        now = QDateTime.currentDateTime()
        zones = [("Jakarta", 0), ("London", -7), ("New York", -12), ("Tokyo", 2)]
        for city, offset in zones:
            lbl = self.findChild(QLabel, f"clock_{city}")
            if lbl:
                t = now.addSecs(offset * 3600)
                lbl.setText(t.toString("HH:mm:ss"))

    def update_theme(self, theme):
        if theme == "light":
            row_bg = "background: rgba(0,0,0,0.05); border-radius: 10px; padding: 10px;"
            text_color = "color: black;"
        else:
            row_bg = "background: rgba(255,255,255,0.05); border-radius: 10px; padding: 10px;"
            text_color = "color: white;"
            
        # Update all rows
        for i in range(self.layout().count()):
            item = self.layout().itemAt(i)
            if item and item.widget():
                w = item.widget()
                if isinstance(w, QFrame):
                    w.setStyleSheet(row_bg)
                    # Update all labels inside
                    for child in w.findChildren(QLabel):
                        child.setStyleSheet(text_color)

class TimeTools(QWidget):
    """Main Time Tools Application"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabWidget::pane { border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 10px; top: -1px; background: rgba(30, 30, 45, 0.5); }
            QTabBar::tab { background: transparent; color: rgba(255, 255, 255, 0.5); padding: 12px 20px; font-weight: bold; }
            QTabBar::tab:selected { color: #00d4ff; border-bottom: 2px solid #00d4ff; }
        """)
        self.tabs.addTab(StopwatchTab(), "⏲️ Stopwatch")
        self.tabs.addTab(TimerTab(), "⏳ Timer")
        self.tabs.addTab(WorldClockTab(), "🌍 Jam Dunia")
        layout.addWidget(self.tabs)

    def update_theme(self, theme):
        # Update TabWidget style
        if theme == "light":
            self.tabs.setStyleSheet("""
                QTabWidget::pane { border: 1px solid rgba(0, 0, 0, 0.1); border-radius: 10px; top: -1px; background: rgba(240, 240, 245, 0.5); }
                QTabBar::tab { background: transparent; color: rgba(0, 0, 0, 0.5); padding: 12px 20px; font-weight: bold; }
                QTabBar::tab:selected { color: #0078d4; border-bottom: 2px solid #0078d4; }
            """)
        else:
            self.tabs.setStyleSheet("""
                QTabWidget::pane { border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 10px; top: -1px; background: rgba(30, 30, 45, 0.5); }
                QTabBar::tab { background: transparent; color: rgba(255, 255, 255, 0.5); padding: 12px 20px; font-weight: bold; }
                QTabBar::tab:selected { color: #00d4ff; border-bottom: 2px solid #00d4ff; }
            """)
            
        # Propagate to tabs
        for i in range(self.tabs.count()):
            w = self.tabs.widget(i)
            if hasattr(w, 'update_theme'):
                w.update_theme(theme)
