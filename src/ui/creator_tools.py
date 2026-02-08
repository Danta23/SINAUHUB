"""
Creator Tools Module
Hub for productivity and creative tools
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QFrame, QScrollArea, QPushButton, QGridLayout)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QPixmap, QColor
from src.utils.visuals import FluidBackgroundWidget
import webbrowser

class ToolCard(QFrame):
    """Card for each tool in the hub"""
    def __init__(self, title, desc, icon_text, link=None, callback=None, parent=None):
        super().__init__(parent)
        self.link = link
        self.callback = callback
        self.setObjectName("toolCard")
        self.setFixedSize(220, 240)
        self.setStyleSheet("""
            QFrame#toolCard {
                background-color: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 15px;
            }
            QFrame#toolCard:hover {
                background-color: rgba(255, 255, 255, 0.1);
                border: 1px solid rgba(0, 120, 212, 0.5);
            }
        """)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 25, 20, 20)
        layout.setAlignment(Qt.AlignCenter)
        
        icon_label = QLabel(icon_text)
        icon_label.setStyleSheet("font-size: 50px; margin-bottom: 10px; background: transparent;")
        icon_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(icon_label)
        
        title_label = QLabel(title)
        title_label.setStyleSheet("color: white; font-weight: bold; font-size: 16px;")
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)
        
        desc_label = QLabel(desc)
        desc_label.setWordWrap(True)
        desc_label.setAlignment(Qt.AlignCenter)
        desc_label.setStyleSheet("color: rgba(255, 255, 255, 0.5); font-size: 11px;")
        layout.addWidget(desc_label)
        
        layout.addStretch()
        
        launch_btn = QPushButton("Buka")
        launch_btn.setFixedSize(120, 35)
        launch_btn.setCursor(Qt.PointingHandCursor)
        launch_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078d4;
                color: white;
                border-radius: 6px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0086ed;
            }
        """)
        launch_btn.clicked.connect(self.launch)
        layout.addWidget(launch_btn, alignment=Qt.AlignCenter)

    def launch(self):
        if self.callback:
            self.callback()
        elif self.link:
            webbrowser.open(self.link)

class CreatorTools(QWidget):
    """Creator Tools Hub for SINAUHUB"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
    
    def setup_ui(self):
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Background
        self.bg = FluidBackgroundWidget(self, blob_count=7)
        self.main_layout.addWidget(self.bg)
        
        # Content Container
        self.container = QVBoxLayout(self.bg)
        self.container.setContentsMargins(40, 40, 40, 40)
        self.container.setSpacing(30)
        
        # Header
        header = QVBoxLayout()
        title = QLabel("Creator Tools")
        title.setStyleSheet("color: white; font-size: 32px; font-weight: bold;")
        header.addWidget(title)
        
        subtitle = QLabel("Tingkatkan produktivitas dan kreativitas Anda dengan alat pilihan kami.")
        subtitle.setStyleSheet("color: rgba(255, 255, 255, 0.6); font-size: 14px;")
        header.addWidget(subtitle)
        self.container.addLayout(header)
        
        # Tools Grid
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("background: transparent;")
        
        scroll_content = QWidget()
        scroll_content.setStyleSheet("background: transparent;")
        grid_layout = QGridLayout(scroll_content)
        grid_layout.setSpacing(30)
        grid_layout.setContentsMargins(0, 0, 0, 0)
        
        tools = [
            ("Microsoft Office", "Tulis dokumen, buat presentasi, dan kelola data.", "📁", "https://www.office.com"),
            ("Canva Design", "Buat desain grafis untuk poster, sosial media, dsb.", "🎨", "https://www.canva.com"),
            ("AI Helper", "Chat bot asisten pembelajar untuk menjawab pertanyaanmu.", "🤖", "https://chatgpt.com"),
            ("Code Editor", "Editor kode ringkas untuk belajar pemrograman.", "💻", "https://vscode.dev"),
            ("Translator", "Terjemahkan bahasa dengan cepat dan akurat.", "🌐", "https://translate.google.com"),
            ("Mind Map", "Visualisasikan ide-ide Anda dengan peta pikiran.", "🧠", "https://www.mindmup.com")
        ]
        
        for i, (name, desc, icon, link) in enumerate(tools):
            card = ToolCard(name, desc, icon, link)
            grid_layout.addWidget(card, i // 3, i % 3)
            
        grid_layout.setRowStretch(grid_layout.rowCount(), 1)
        grid_layout.setColumnStretch(3, 1)
        
        scroll.setWidget(scroll_content)
        self.container.addWidget(scroll)

    def update_theme(self, theme):
        """Update creator tools theme"""
        if theme == "light":
            self.bg.bg_color = QColor(240, 240, 245)
        else:
            self.bg.bg_color = QColor(10, 15, 30)
