"""
Sidebar Module
Navigation sidebar component
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QPushButton, 
                             QScrollArea, QFrame)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont, QPixmap, QIcon
from PyQt5.QtCore import QSize
import os
from config import SIDEBAR_WIDTH, ASSETS_DIR


class Sidebar(QFrame):
    """Floating Sidebar navigation component with Glassmorphism"""
    
    dashboard_clicked = pyqtSignal()
    feed_clicked = pyqtSignal()
    ejajan_clicked = pyqtSignal()
    utilities_clicked = pyqtSignal()
    mading_clicked = pyqtSignal()
    games_clicked = pyqtSignal()
    profile_settings_clicked = pyqtSignal()
    logout_clicked = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedWidth(SIDEBAR_WIDTH)
        # Enable absolute positioning if parent exists
        if parent:
            self.setParent(parent)
        
        self.setObjectName("sidebar")
        self.setup_ui()
    
    def setup_ui(self):
        """Setup sidebar UI with Glassmorphism"""
        self.setProperty("class", "glass-card")
        
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 20, 10, 20)
        layout.setSpacing(8)
        
        # Logo/Title
        logo_label = QLabel("SINAUHUB")
        logo_font = QFont("Segoe UI", 18, QFont.Bold)
        logo_label.setFont(logo_font)
        logo_label.setAlignment(Qt.AlignCenter)
        logo_label.setStyleSheet("color: #0078d4; margin-bottom: 20px;")
        layout.addWidget(logo_label)
        
        # Navigation buttons
        self.dashboard_btn = self._create_nav_button("📊  Dashboard", self.dashboard_clicked)
        layout.addWidget(self.dashboard_btn)
        
        self.feed_btn = self._create_nav_button("📱  Social Feed", self.feed_clicked)
        layout.addWidget(self.feed_btn)
        
        self.ejajan_btn = self._create_nav_button("🍔  E-Jajan", self.ejajan_clicked)
        layout.addWidget(self.ejajan_btn)
        
        self.utilities_btn = self._create_nav_button("🛠️  Utilities Hub", self.utilities_clicked)
        layout.addWidget(self.utilities_btn)
        
        self.mading_btn = self._create_nav_button("📌  E-Mading", self.mading_clicked)
        layout.addWidget(self.mading_btn)
        
        self.games_btn = self._create_nav_button("🎮  Games", self.games_clicked)
        layout.addWidget(self.games_btn)
        
        self.profile_settings_btn = self._create_nav_button("👤  Profil & Pengaturan", self.profile_settings_clicked)
        layout.addWidget(self.profile_settings_btn)
        
        layout.addSpacing(20)
        
        # Divider
        divider = QFrame()
        divider.setFixedHeight(1)
        divider.setStyleSheet("background-color: rgba(255, 255, 255, 0.1); margin: 10px 0;")
        layout.addWidget(divider)
        
        layout.addSpacing(10)
        
        # Logout button
        self.logout_btn = QPushButton("🚪 Logout")
        self.logout_btn.clicked.connect(self.logout_clicked.emit)
        self.logout_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(211, 47, 47, 0.1);
                color: #ff5252;
                border: 1px solid rgba(211, 47, 47, 0.2);
                padding: 12px;
                text-align: left;
                font-weight: bold;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: rgba(211, 47, 47, 0.2);
            }
        """)
        layout.addWidget(self.logout_btn)
        
        # Stretch at bottom
        layout.addStretch()
        
        self.setLayout(layout)
        self.update_theme("dark")
    
    def _create_nav_button(self, text: str, signal) -> QPushButton:
        """Create a navigation button with glass hover effect"""
        btn = QPushButton(text)
        btn.clicked.connect(signal.emit)
        btn.setCursor(Qt.PointingHandCursor)
        btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: white;
                border: 1px solid transparent;
                border-radius: 8px;
                padding: 12px 15px;
                text-align: left;
                font-size: 14px;
                font-weight: 500;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.08);
                border: 1px solid rgba(255, 255, 255, 0.1);
            }
            QPushButton:pressed {
                background-color: rgba(0, 120, 212, 0.2);
                border: 1px solid rgba(0, 120, 212, 0.3);
            }
        """)
        return btn
    
    def update_theme(self, theme: str):
        """Update sidebar styling based on theme"""
        # List of navigation buttons to update
        nav_buttons = [
            self.dashboard_btn, self.feed_btn, self.ejajan_btn, self.utilities_btn,
            self.mading_btn, self.games_btn, self.profile_settings_btn
        ]

        if theme == "dark":
            self.setStyleSheet("""
                QFrame#sidebar {
                    background-color: rgba(30, 30, 30, 0.7);
                    border: 1px solid rgba(255, 255, 255, 0.1);
                    border-radius: 20px;
                }
            """)
            # Update nav buttons for dark (ensure text is light)
            for btn in nav_buttons:
                # preserve existing hover/pressed rules but ensure text color
                base = btn.styleSheet()
                if "color:" in base:
                    # replace any explicit color declarations
                    base = base.replace("color: black;", "color: white;")
                    base = base.replace("color: #000000;", "color: #ffffff;")
                else:
                    base += "\nQPushButton { color: white; }"
                btn.setStyleSheet(base)

            # Logout button accent for dark
            self.logout_btn.setStyleSheet(self.logout_btn.styleSheet().replace("#ff5252", "#ff5252"))
        else:
            self.setStyleSheet("""
                QFrame#sidebar {
                    background-color: rgba(255, 255, 255, 0.95);
                    border: 1px solid rgba(0, 0, 0, 0.05);
                    border-radius: 20px;
                }
            """)
            # Update nav buttons for light (ensure text is dark)
            for btn in nav_buttons:
                base = btn.styleSheet()
                if "color:" in base:
                    base = base.replace("color: white;", "color: black;")
                    base = base.replace("color: #ffffff;", "color: #000000;")
                else:
                    base += "\nQPushButton { color: black; }"
                btn.setStyleSheet(base)

            # Logout button accent for light
            self.logout_btn.setStyleSheet(self.logout_btn.styleSheet().replace("#ff5252", "#b00020"))
