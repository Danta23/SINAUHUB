from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

class WidgetSelectorPanel(QFrame):
    """Embedded panel to choose and add new widgets"""
    widget_selected = pyqtSignal(str)
    close_requested = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("widgetSelectorPanel")
        self.setFixedSize(400, 500)
        self.setStyleSheet("""
            QFrame#widgetSelectorPanel {
                background-color: #1a1f33;
                border: 2px solid rgba(255, 255, 255, 0.2);
                border-radius: 15px;
            }
        """)
        
        # Make it float above other widgets
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground, False)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Header with close button
        header = QHBoxLayout()
        self.title = QLabel("Pilih Widget")
        self.title.setStyleSheet("font-size: 24px; font-weight: bold; color: white;")
        header.addWidget(self.title)
        
        close_btn = QPushButton("✕")
        close_btn.setFixedSize(30, 30)
        close_btn.setCursor(Qt.PointingHandCursor)
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(255, 255, 255, 0.1);
                color: white;
                border-radius: 15px;
                font-size: 18px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: rgba(255, 0, 0, 0.5);
            }
        """)
        close_btn.clicked.connect(self.close_requested.emit)
        header.addWidget(close_btn)
        layout.addLayout(header)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("background: transparent;")
        
        container = QWidget()
        container.setStyleSheet("background: transparent;")
        c_layout = QVBoxLayout(container)
        c_layout.setSpacing(10)
        
        widgets = [
            ("🕒 Jam & Kalender", "clock"),
            ("⛅ Cuaca", "weather"),
            ("⏱️ Stopwatch", "stopwatch"),
            ("📝 Todo List", "todo"),
            ("📌 Catatan Tempel", "note"),
            ("🎮 Mini Game (Tic-Tac-Toe)", "tictactoe"),
            ("🎵 Music Popular Highlights", "spotify"),
            ("📰 Berita & Info Sekolah", "news"),
            ("🧩 Sudoku 4x4", "sudoku"),
            ("🧠 Memory Match", "memory"),
            ("➗ Math Sprint", "math"),
            ("🔠 Word Scramble", "scramble"),
            ("🐍 Snake Game", "snake"),
            ("🔢 2048 Puzzle", "2048"),
            ("❓ Quiz Pintar", "quiz"),
            ("🐦 Flappy Bird", "flappy"),
            ("🛸 Space Invaders", "invaders"),
            ("😵 Hangman Challenge", "hangman")
        ]
        
        self.selector_btns = []
        for name, key in widgets:
            btn = QPushButton(name)
            btn.setFixedHeight(50)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: rgba(255, 255, 255, 0.05);
                    border: 1px solid rgba(255, 255, 255, 0.1);
                    border-radius: 10px;
                    text-align: left;
                    padding-left: 20px;
                    font-size: 14px;
                    color: white;
                }
                QPushButton:hover {
                    background-color: rgba(255, 255, 255, 0.1);
                    border: 1px solid #0078d4;
                }
            """)
            btn.clicked.connect(lambda checked, k=key: self.select(k))
            c_layout.addWidget(btn)
            self.selector_btns.append(btn)
        
        scroll.setWidget(container)
        layout.addWidget(scroll)
        
        # Initially hidden
        self.hide()

    def update_theme(self, theme):
        if theme == "light":
            self.setStyleSheet("""
                QFrame#widgetSelectorPanel {
                    background-color: #f0f0f5;
                    border: 2px solid rgba(0, 0, 0, 0.2);
                    border-radius: 15px;
                }
            """)
            if hasattr(self, 'title'):
                self.title.setStyleSheet("font-size: 24px; font-weight: bold; color: black;")
            btn_style = """
                QPushButton {
                    background-color: rgba(0, 0, 0, 0.05);
                    border: 1px solid rgba(0, 0, 0, 0.1);
                    border-radius: 10px;
                    text-align: left;
                    padding-left: 20px;
                    font-size: 14px;
                    color: black;
                }
                QPushButton:hover {
                    background-color: rgba(0, 0, 0, 0.1);
                    border: 1px solid #0078d4;
                }
            """
        else:
            self.setStyleSheet("""
                QFrame#widgetSelectorPanel {
                    background-color: #1a1f33;
                    border: 2px solid rgba(255, 255, 255, 0.2);
                    border-radius: 15px;
                }
            """)
            if hasattr(self, 'title'):
                self.title.setStyleSheet("font-size: 24px; font-weight: bold; color: white;")
            btn_style = """
                QPushButton {
                    background-color: rgba(255, 255, 255, 0.05);
                    border: 1px solid rgba(255, 255, 255, 0.1);
                    border-radius: 10px;
                    text-align: left;
                    padding-left: 20px;
                    font-size: 14px;
                    color: white;
                }
                QPushButton:hover {
                    background-color: rgba(255, 255, 255, 0.1);
                    border: 1px solid #0078d4;
                }
            """
            
        for btn in self.selector_btns:
            btn.setStyleSheet(btn_style)
        
    def select(self, key):
        self.widget_selected.emit(key)
        self.hide()
    
    def show_at_center(self, parent_widget):
        """Show the panel centered in the parent widget"""
        self.show()
        self.raise_()
        
        # Center in parent
        parent_rect = parent_widget.rect()
        x = (parent_rect.width() - self.width()) // 2
        y = (parent_rect.height() - self.height()) // 2
        self.move(x, y)
