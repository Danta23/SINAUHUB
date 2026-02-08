from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QGridLayout, QPushButton, QLabel, QMessageBox)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont

class TicTacToeGame(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.turn = 'X'
        self.board = [''] * 9
        self.game_active = True
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Header
        self.status_label = QLabel(f"Player {self.turn}'s Turn")
        self.status_label.setFont(QFont("Segoe UI", 18, QFont.Bold))
        self.status_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.status_label)
        
        # Board
        grid_widget = QWidget()
        self.grid = QGridLayout(grid_widget)
        self.buttons = []
        
        for i in range(9):
            btn = QPushButton("")
            btn.setFixedSize(100, 100)
            btn.setFont(QFont("Segoe UI", 36, QFont.Bold))
            btn.clicked.connect(lambda _, x=i: self.handle_click(x))
            self.grid.addWidget(btn, i // 3, i % 3)
            self.buttons.append(btn)
            
        layout.addWidget(grid_widget, alignment=Qt.AlignCenter)
        
        # Reset Button
        reset_btn = QPushButton("Restart Game")
        reset_btn.setStyleSheet("""
            background-color: #0078d4;
            color: white;
            padding: 10px 20px;
            border-radius: 5px;
            font-weight: bold;
        """)
        reset_btn.clicked.connect(self.reset_game)
        layout.addWidget(reset_btn, alignment=Qt.AlignCenter)

    def handle_click(self, index):
        if not self.game_active or self.board[index] != '':
            return
            
        self.board[index] = self.turn
        self.buttons[index].setText(self.turn)
        
        if self.check_winner():
            self.game_active = False
            self.status_label.setText(f"Player {self.turn} WINS! 🏆")
            QMessageBox.information(self, "Game Over", f"Player {self.turn} Wins!")
        elif '' not in self.board:
            self.game_active = False
            self.status_label.setText("It's a Draw! 🤝")
        else:
            self.turn = 'O' if self.turn == 'X' else 'X'
            self.status_label.setText(f"Player {self.turn}'s Turn")

    def check_winner(self):
        winning_combos = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8), # Rows
            (0, 3, 6), (1, 4, 7), (2, 5, 8), # Cols
            (0, 4, 8), (2, 4, 6)             # Diagonals
        ]
        
        for a, b, c in winning_combos:
            if self.board[a] == self.board[b] == self.board[c] and self.board[a] != '':
                self.buttons[a].setStyleSheet("background-color: #4CAF50; color: white;")
                self.buttons[b].setStyleSheet("background-color: #4CAF50; color: white;")
                self.buttons[c].setStyleSheet("background-color: #4CAF50; color: white;")
                return True
        return False

    def reset_game(self):
        self.turn = 'X'
        self.board = [''] * 9
        self.game_active = True
        self.status_label.setText(f"Player {self.turn}'s Turn")
        for btn in self.buttons:
            btn.setText("")
            btn.setStyleSheet("")
