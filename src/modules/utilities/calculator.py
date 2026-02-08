from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QGridLayout, QPushButton, QLineEdit)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class Calculator(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Calculator")
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignRight)
        self.display.setFixedHeight(60)
        self.display.setFont(QFont("Segoe UI", 24))
        layout.addWidget(self.display)
        
        grid_layout = QGridLayout()
        grid_layout.setSpacing(10)
        
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            'C', '0', '=', '+'
        ]
        
        row, col = 0, 0
        for btn_text in buttons:
            btn = QPushButton(btn_text)
            btn.setFixedSize(60, 60)
            btn.setFont(QFont("Segoe UI", 14))
            
            if btn_text in ['/', '*', '-', '+', '=']:
                btn.setStyleSheet("background-color: #0078d4; color: white; border-radius: 30px;")
            elif btn_text == 'C':
                 btn.setStyleSheet("background-color: #d32f2f; color: white; border-radius: 30px;")
            else:
                btn.setStyleSheet("background-color: #333; color: white; border-radius: 30px;")
                
            btn.clicked.connect(lambda _, t=btn_text: self.on_button_click(t))
            grid_layout.addWidget(btn, row, col)
            
            col += 1
            if col > 3:
                col = 0
                row += 1
                
        layout.addLayout(grid_layout)

    def on_button_click(self, text):
        if text == 'C':
            self.display.clear()
        elif text == '=':
            try:
                # Basic eval - safe enough for a local calculator widget with controlled input
                result = str(eval(self.display.text())) 
                self.display.setText(result)
            except Exception:
                self.display.setText("Error")
        else:
            current_text = self.display.text()
            if self.display.text() == "Error":
                current_text = ""
            self.display.setText(current_text + text)
