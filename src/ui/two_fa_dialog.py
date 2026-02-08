"""
Two-Factor Authentication Dialog Module
"""

from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, 
                             QPushButton, QMessageBox)
from PyQt5.QtCore import Qt, pyqtSignal, QTimer
from PyQt5.QtGui import QFont
from src.auth import AuthManager
from src.resources import StyleManager
from src.utils.animations import AnimationManager


class TwoFADialog(QDialog):
    """Two-Factor Authentication Dialog"""
    
    verification_complete = pyqtSignal()
    
    def __init__(self, parent=None, auth_manager: AuthManager = None):
        super().__init__(parent)
        self.auth_manager = auth_manager or AuthManager()
        self.style_manager = StyleManager()
        self.animation_manager = AnimationManager()
        self.setWindowTitle("E-Mading - Two-Factor Authentication")
        self.setGeometry(100, 100, 450, 300)
        self.setModal(True)
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_timer)
        self.time_remaining = 300  # 5 minutes
        self.setup_ui()
        # Apply dark theme
        self.setStyleSheet(self.style_manager.get_dark_theme())
        self.start_timer()
    
    def setup_ui(self):
        """Setup 2FA UI"""
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Title
        title = QLabel("Two-Factor Authentication")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignCenter)
        # Qt's QSS does not support `text-shadow`; use color only
        title.setStyleSheet("color: #0095ff;")
        layout.addWidget(title)
        
        # Instruction
        instruction = QLabel("A verification code has been sent to your email.\nPlease enter it below:")
        instruction.setAlignment(Qt.AlignCenter)
        instruction.setWordWrap(True)
        instruction.setStyleSheet("color: white; font-size: 11pt;")
        layout.addWidget(instruction)
        
        # Code input label
        code_label = QLabel("Verification Code")
        code_label.setStyleSheet("color: white; font-weight: bold;")
        layout.addWidget(code_label)
        
        # Code input
        self.code_input = QLineEdit()
        self.code_input.setPlaceholderText("Enter 6-digit code")
        self.code_input.setMaxLength(6)
        self.code_input.setAlignment(Qt.AlignCenter)
        self.code_input.setMinimumHeight(45)
        code_font = QFont()
        code_font.setPointSize(18)
        self.code_input.setFont(code_font)
        self.code_input.setStyleSheet("""
            QLineEdit {
                background-color: rgba(30, 30, 30, 0.6);
                color: #ffffff;
                border: 1px solid rgba(0, 120, 212, 0.3);
                border-radius: 6px;
                padding: 8px 12px;
                selection-background-color: rgba(0, 120, 212, 0.5);
            }
            QLineEdit:focus {
                border: 1px solid rgba(0, 120, 212, 0.6);
                box-shadow: 0 0 12px rgba(0, 120, 212, 0.3);
            }
        """)
        layout.addWidget(self.code_input)
        
        # Timer label
        self.timer_label = QLabel("Time remaining: 5:00")
        self.timer_label.setAlignment(Qt.AlignCenter)
        self.timer_label.setStyleSheet("color: #ff9800; font-weight: bold; font-size: 11pt;")
        layout.addWidget(self.timer_label)
        
        # Buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)
        
        verify_btn = QPushButton("Verify")
        verify_btn.setMinimumHeight(40)
        verify_btn.clicked.connect(self.verify_code)
        button_layout.addWidget(verify_btn)
        
        resend_btn = QPushButton("Resend Code")
        resend_btn.setMinimumHeight(40)
        resend_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #0095ff;
                border: 1px solid rgba(0, 120, 212, 0.4);
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                border: 1px solid rgba(0, 120, 212, 0.7);
                background-color: rgba(0, 120, 212, 0.1);
            }
        """)
        resend_btn.clicked.connect(self.resend_code)
        button_layout.addWidget(resend_btn)
        
        layout.addLayout(button_layout)
        layout.addStretch()
        
        self.setLayout(layout)
    
    def showEvent(self, event):
        """Show event - apply fade-in animation"""
        super().showEvent(event)
        self.animation_manager.fade_in(self, duration=400)
    
    def start_timer(self):
        """Start the countdown timer"""
        self.timer.start(1000)  # Update every second
    
    def update_timer(self):
        """Update timer display"""
        self.time_remaining -= 1
        
        minutes = self.time_remaining // 60
        seconds = self.time_remaining % 60
        
        self.timer_label.setText(f"Time remaining: {minutes}:{seconds:02d}")
        
        if self.time_remaining <= 0:
            self.timer.stop()
            QMessageBox.warning(self, "Timeout", "Verification code has expired. Please request a new one.")
            self.reject()
    
    def verify_code(self):
        """Verify the entered code"""
        code = self.code_input.text().strip()
        
        if not code or len(code) != 6:
            QMessageBox.warning(self, "Input Error", "Please enter a valid 6-digit code")
            return
        
        success, message = self.auth_manager.verify_2fa(code)
        
        if success:
            self.timer.stop()
            QMessageBox.information(self, "Success", "Verification successful!")
            self.verification_complete.emit()
            self.accept()
        else:
            QMessageBox.warning(self, "Verification Failed", message)
            self.code_input.clear()
            self.code_input.setFocus()
    
    def resend_code(self):
        """Resend 2FA code"""
        success, message = self.auth_manager.request_2fa()
        
        if success:
            QMessageBox.information(self, "Code Sent", message)
            # Reset timer
            self.time_remaining = 300
            self.timer.start()
        else:
            QMessageBox.warning(self, "Failed", message)
    
    def closeEvent(self, event):
        """Handle dialog close"""
        self.timer.stop()
        super().closeEvent(event)
