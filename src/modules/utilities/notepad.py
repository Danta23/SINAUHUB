"""
Notepad Module
A simple text editor for SINAUHUB
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTextEdit, 
                             QPushButton, QFileDialog, QLabel)
from PyQt5.QtCore import Qt

class NotepadApp(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        header = QHBoxLayout()
        title = QLabel("Catatan Sekolah")
        title.setStyleSheet("color: white; font-size: 20px; font-weight: bold;")
        header.addWidget(title)
        
        save_btn = QPushButton("Simpan")
        save_btn.clicked.connect(self.save_file)
        header.addWidget(save_btn)
        
        save_btn.setStyleSheet("background: #27ae60; color: white; border-radius: 8px; padding: 8px 15px; font-weight: bold;")
        layout.addLayout(header)
        
        self.editor = QTextEdit()
        self.editor.setPlaceholderText("Tulis catatan atau tugasmu di sini...")
        self.editor.setStyleSheet("""
            QTextEdit {
                background-color: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 15px;
                color: white;
                font-family: 'Consolas', 'Courier New';
                font-size: 14px;
                padding: 15px;
            }
        """)
        layout.addWidget(self.editor)

    def save_file(self):
        filename, _ = QFileDialog.getSaveFileName(self, "Simpan Catatan", "", "Text Files (*.txt)")
        if filename:
            with open(filename, 'w') as f:
                f.write(self.editor.toPlainText())
