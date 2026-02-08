from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, 
                             QLabel, QPushButton, QScrollArea, QFrame)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QColor
from src.utils.visuals import FluidBackgroundWidget
from src.ui.widgets import (TicTacToeWidget, SnakeWidget, Widget2048, 
                             QuizWidget, FlappyBirdWidget, SpaceInvadersWidget, 
                             HangmanWidget, MemoryMatchWidget, MathSprintWidget, 
                             WordScrambleWidget, SudokuWidget, LeaderboardWidget)

class GameCard(QFrame):
    """Card for each game in the launcher"""
    def __init__(self, title, tag, key, cls, callback, parent=None):
        super().__init__(parent)
        self.callback = callback
        self.tag = tag
        self.setObjectName("gameCard")
        self.setFixedSize(220, 260)
        self.setStyleSheet("""
            QFrame#gameCard {
                background-color: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 20px;
            }
            QFrame#gameCard:hover {
                background-color: rgba(0, 120, 212, 0.1);
                border: 1px solid rgba(0, 120, 212, 0.5);
            }
        """)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 25, 20, 25)
        layout.setSpacing(10)
        
        self.tag_lbl = QLabel(tag.upper())
        self.tag_lbl.setStyleSheet("color: #0078d4; font-size: 10px; font-weight: bold;")
        layout.addWidget(self.tag_lbl)
        
        self.name_lbl = QLabel(title)
        self.name_lbl.setWordWrap(True)
        self.name_lbl.setFont(QFont("Segoe UI", 16, QFont.Bold))
        self.name_lbl.setStyleSheet("color: white; font-size: 16px; font-weight: bold;")
        layout.addWidget(self.name_lbl)
        
        layout.addStretch()
        
        play_btn = QPushButton("Main Sekarang")
        play_btn.setCursor(Qt.PointingHandCursor)
        play_btn.clicked.connect(lambda: self.callback(cls, title))
        play_btn.setStyleSheet("""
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
        layout.addWidget(play_btn)

    def update_theme(self, theme):
        if theme == "light":
            bg = "rgba(0, 0, 0, 0.05)"
            border = "rgba(0, 0, 0, 0.1)"
            h_bg = "rgba(0, 120, 212, 0.08)"
            h_border = "rgba(0, 120, 212, 0.4)"
            name_color = "black"
        else:
            bg = "rgba(255, 255, 255, 0.05)"
            border = "rgba(255, 255, 255, 0.1)"
            h_bg = "rgba(0, 120, 212, 0.1)"
            h_border = "rgba(0, 120, 212, 0.5)"
            name_color = "white"

        self.setStyleSheet(f"""
            QFrame#gameCard {{
                background-color: {bg};
                border: 1px solid {border};
                border-radius: 20px;
            }}
            QFrame#gameCard:hover {{
                background-color: {h_bg};
                border: 1px solid {h_border};
            }}
        """)
        self.name_lbl.setStyleSheet(f"color: {name_color}; font-size: 16px; font-weight: bold;")

class GameLauncher(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.setup_ui()

    def setup_ui(self):
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        # Background
        self.bg = FluidBackgroundWidget(self, blob_count=7)
        self.main_layout.addWidget(self.bg)
        
        # Content Container
        self.container = QVBoxLayout(self.bg)
        self.container.setContentsMargins(40, 40, 40, 40)
        self.container.setSpacing(20)

        # Header Section
        header = QHBoxLayout()
        title_box = QVBoxLayout()
        self.title_label = QLabel("SinauHub Games Hub 🎮")
        self.title_label.setFont(QFont("Segoe UI", 28, QFont.Bold))
        self.title_label.setStyleSheet("color: white;")
        title_box.addWidget(self.title_label)
        
        self.subtitle_label = QLabel("Area Belajar & Bermain (E-Mabar)")
        self.subtitle_label.setStyleSheet("color: white; font-size: 16px;")
        title_box.addWidget(self.subtitle_label)
        header.addLayout(title_box)
        header.addStretch()
        
        self.container.addLayout(header)
        
        # Scroll Area for the Grid
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("background: transparent;")
        
        scroll_content = QWidget()
        scroll_content.setStyleSheet("background: transparent;")
        self.scroll_layout = QVBoxLayout(scroll_content)
        
        # Grid for Games
        grid_container = QWidget()
        self.grid = QGridLayout(grid_container)
        self.grid.setSpacing(25)
        self.grid.setContentsMargins(0, 20, 0, 20)
        
        self.games = [
            ("🐍 Snake Arcade", "Klasik", "snake", SnakeWidget),
            ("🔢 2048 Puzzle", "Logika", "2048", Widget2048),
            ("🐦 Flappy Bird", "Refleks", "flappy", FlappyBirdWidget),
            ("🛸 Space Invaders", "Aksi", "invaders", SpaceInvadersWidget),
            ("❌ Tic Tac Toe", "Strategi", "tictactoe", TicTacToeWidget),
            ("🧠 Memory Match", "Memori", "memory", MemoryMatchWidget),
            ("🧩 Sudoku 4x4", "Pikir", "sudoku", SudokuWidget),
            ("😵 Hangman", "Kata", "hangman", HangmanWidget),
            ("❓ Quiz Pintar", "Edukasi", "quiz", QuizWidget),
            ("➗ Math Sprint", "Hitung", "math", MathSprintWidget),
            ("🔠 Word Scramble", "Bahasa", "scramble", WordScrambleWidget)
        ]
        
        self.cards = []
        for i, (name, tag, key, cls) in enumerate(self.games):
            card = GameCard(name, tag, key, cls, self.launch_game)
            self.grid.addWidget(card, i // 4, i % 4)
            self.cards.append(card)
            
        self.scroll_layout.addWidget(grid_container)
        
        # Leaderboard Preview Section
        lb_title = QLabel("🏆 Global Leaderboard (Top Players)")
        lb_title.setFont(QFont("Segoe UI", 18, QFont.Bold))
        lb_title.setStyleSheet("color: #ffcc00; margin-top: 30px;")
        self.scroll_layout.addWidget(lb_title)
        
        # Use real LeaderboardWidget (Global - No game_key)
        self.leaderboard = LeaderboardWidget(parent=self)
        self.leaderboard.setMinimumHeight(300)
        self.scroll_layout.addWidget(self.leaderboard)
        
        self.scroll_layout.addStretch()
        
        scroll.setWidget(scroll_content)
        self.container.addWidget(scroll)

    def update_theme(self, theme):
        if theme == "light":
            self.bg.bg_color = QColor(240, 240, 245)
            self.title_label.setStyleSheet("color: black;")
            self.subtitle_label.setStyleSheet("color: black; font-size: 16px;")
        else:
            self.bg.bg_color = QColor(10, 15, 30)
            self.title_label.setStyleSheet("color: white;")
            self.subtitle_label.setStyleSheet("color: white; font-size: 16px;")
            
        for card in self.cards:
            card.update_theme(theme)
        
        # Leaderboard might need theme update too
        if hasattr(self.leaderboard, 'update_theme'):
            self.leaderboard.update_theme(theme)

    def launch_game(self, cls, title):
        if hasattr(self.main_window, 'launch_game'):
            # Pass auth_manager if main_window has it
            auth = getattr(self.main_window, 'auth_manager', None)
            game_instance = cls(auth_manager=auth)
            game_instance.setMinimumSize(400, 400)
            self.main_window.launch_game(game_instance, title)
