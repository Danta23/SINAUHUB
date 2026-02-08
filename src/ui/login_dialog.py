from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, 
                             QPushButton, QTabWidget, QWidget, QMessageBox, QCheckBox,
                             QFrame, QGridLayout, QButtonGroup)
from PyQt5.QtCore import Qt, pyqtSignal, QSize, QPoint
from PyQt5.QtGui import QFont, QIcon, QPixmap
from src.auth import AuthManager
from src.resources import StyleManager
from src.utils.animations import AnimationManager
from src.utils.visuals import FluidBackgroundWidget
import config


class LoginDialog(QDialog):
    """Premium Login dialog with Cyber Stars CTF style"""
    
    login_successful = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.auth_manager = getattr(parent, 'auth_manager', AuthManager())
        self.style_manager = StyleManager()
        self.animation_manager = AnimationManager()
        self.setWindowTitle("SINAUHUB - Secure Login")
        self.resize(1000, 700) # Larger size for the full experience
        
        # Auto-register testing user if it doesn't exist
        test_email = "dantariverharits23@gmail.com"
        test_pass = "dantariver23"
        if not self.auth_manager.db.get_user_by_email(test_email):
            self.auth_manager.register_local(test_email, "DantaRiver", test_pass, "Testing User")
            
        self.setup_ui()
    
    def setup_ui(self):
        """Setup login UI with Fluid Background and CTF card"""
        # ... (outer layout code)
        self.outer_layout = QVBoxLayout(self)
        self.outer_layout.setContentsMargins(0, 0, 0, 0)
        
        # Fluid Background
        self.bg = FluidBackgroundWidget(self)
        self.outer_layout.addWidget(self.bg)
        
        # Center the login card
        self.central_container = QVBoxLayout(self.bg)
        self.central_container.setAlignment(Qt.AlignCenter)
        
        # The Glass Login Card
        self.login_card = QFrame()
        self.login_card.setFixedWidth(420)
        self.login_card.setObjectName("loginCard")
        self.login_card.setStyleSheet("""
            QFrame#loginCard {
                background-color: rgba(20, 25, 40, 0.85);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 25px;
            }
        """)
        
        card_layout = QVBoxLayout(self.login_card)
        card_layout.setContentsMargins(40, 40, 40, 40)
        card_layout.setSpacing(15)
        
        # Icon (Fingerprint)
        icon_label = QLabel()
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setText("🧬") # Placeholder for fingerprint icon
        icon_label.setStyleSheet("font-size: 50px; color: #ffcc00; margin-bottom: 10px;")
        card_layout.addWidget(icon_label)
        
        # Titles
        title = QLabel("SINAUHUB")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #ffcc00; font-size: 28px; font-weight: bold; letter-spacing: 2px;")
        card_layout.addWidget(title)
        
        subtitle = QLabel("Sistem Informasi & Pembelajaran Terpadu")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("color: white; font-size: 13px;")
        card_layout.addWidget(subtitle)
        
        card_layout.addSpacing(25)
        
        # Username Input
        user_label = QLabel("EMAIL / USERNAME")
        user_label.setStyleSheet("color: white; font-size: 10px; font-weight: bold;")
        card_layout.addWidget(user_label)
        
        self.email_input = QLineEdit()
        self.email_input.setText("dantariverharits23@gmail.com") # Default for testing
        self.email_input.setMinimumHeight(45)
        self.email_input.setStyleSheet("""
            QLineEdit {
                background-color: rgba(10, 15, 30, 0.8);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 8px;
                color: white;
                padding: 0 15px;
                font-size: 14px;
            }
        """)
        card_layout.addWidget(self.email_input)
        
        # Password Input
        pass_label = QLabel("KATA SANDI")
        pass_label.setStyleSheet("color: white; font-size: 10px; font-weight: bold;")
        card_layout.addWidget(pass_label)
        
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setText("dantariver23") # Default for testing
        self.password_input.setMinimumHeight(45)
        self.password_input.setStyleSheet("""
            QLineEdit {
                background-color: rgba(10, 15, 30, 0.8);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 8px;
                color: white;
                padding: 0 15px;
                font-size: 14px;
            }
        """)
        card_layout.addWidget(self.password_input)
        
        card_layout.addSpacing(20)
        
        # Main Action Button
        self.action_btn = QPushButton("MASUK HALAMAN")
        self.action_btn.setMinimumHeight(52)
        self.action_btn.setCursor(Qt.PointingHandCursor)
        self.action_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #106ebe, stop:1 #0078d4);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 10px;
                color: white;
                font-size: 15px;
                font-weight: bold;
                letter-spacing: 1px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #0086ed, stop:1 #0086ed);
                border: 1px solid rgba(255, 255, 255, 0.3);
            }
        """)
        self.action_btn.clicked.connect(self.login_local)
        card_layout.addWidget(self.action_btn)
        
        # Social Login Buttons (5-Method Grid)
        social_grid = QGridLayout()
        social_grid.setSpacing(10)
        
        # Row 1: Google, Belajar.ID
        self.google_btn = self._create_social_btn("G Google", "#ffffff", "#ea4335", self.login_google)
        self.belajar_btn = self._create_social_btn("📘 Belajar.ID", "#ffffff", "#0078d4", self.login_belajar)
        social_grid.addWidget(self.google_btn, 0, 0)
        social_grid.addWidget(self.belajar_btn, 0, 1)
        
        # Row 2: GitHub, Microsoft
        self.github_btn = self._create_social_btn("🐙 GitHub", "#ffffff", "#24292e", self.login_github)
        self.microsoft_btn = self._create_social_btn("🪟 Microsoft", "#ffffff", "#00a4ef", self.login_microsoft)
        social_grid.addWidget(self.github_btn, 1, 0)
        social_grid.addWidget(self.microsoft_btn, 1, 1)
        
        # Row 3: Games (Full Width)
        self.games_btn = self._create_social_btn("🎮 Game Accounts (Steam/Xbox/PS)", "#ffffff", "#6b46c1", self.login_games)
        social_grid.addWidget(self.games_btn, 2, 0, 1, 2)
        
        card_layout.addLayout(social_grid)
        
        # Registration Link
        self.register_btn = QPushButton("BELUM PUNYA AKUN? DAFTAR")
        self.register_btn.setCursor(Qt.PointingHandCursor)
        self.register_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                color: white;
                border: none;
                font-size: 11px;
                font-weight: bold;
                margin-top: 5px;
            }
            QPushButton:hover {
                color: #ffcc00;
            }
        """)
        self.register_btn.clicked.connect(self.show_register_dialog)
        card_layout.addWidget(self.register_btn)
        
        # Footer in card
        footer = QLabel("SINAUHUB NETWORK PROTOCOL V1\nSECURE ACCESS GATEWAY")
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("color: white; font-size: 9px; margin-top: 20px;")
        card_layout.addWidget(footer)
        
        self.central_container.addWidget(self.login_card)

    def _create_social_btn(self, text, fg, bg, slot):
        """Helper to create stylized social buttons"""
        btn = QPushButton(text)
        btn.setMinimumHeight(42)
        btn.setCursor(Qt.PointingHandCursor)
        btn.setStyleSheet(f"""
            QPushButton {{
                background-color: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 8px;
                color: {fg};
                font-weight: bold;
                font-size: 12px;
            }}
            QPushButton:hover {{
                background-color: {bg}33; /* 20% opacity of the brand color */
                border: 1px solid {bg};
            }}
        """)
        btn.clicked.connect(slot)
        return btn
    
    def _remove_obsolete_methods(self):
        """Placeholder to remove junk code"""
        pass
    
    def showEvent(self, event):
        """Show event - apply fade-in animation"""
        super().showEvent(event)
        self.animation_manager.fade_in(self, duration=500)
    
    def login_local(self):
        """Handle local login"""
        email = self.email_input.text().strip()
        password = self.password_input.text()
        
        if not email or not password:
            QMessageBox.warning(self, "Validation Error", "Please enter email and password")
            return
        
        success, message = self.auth_manager.login_local(email, password)
        
        if success:
            QMessageBox.information(self, "Success", "Login successful!")
            self.login_successful.emit()
            self.accept()
        else:
            QMessageBox.warning(self, "Login Failed", message)
    
    def show_register_dialog(self):
        """Show registration dialog"""
        register_dialog = RegisterDialog(self)
        if register_dialog.exec_() == QDialog.Accepted:
            QMessageBox.information(self, "Success", "Registration successful! Please login.")
    
    def login_google(self):
        """Handle Google login"""
        success, message = self.auth_manager.login_google("user@gmail.com", "Test User")
        self._handle_login_result(success, message, "Google")

    def login_belajar(self):
        """Handle Belajar.ID login"""
        success, message = self.auth_manager.login_belajar_id("user@belajar.id", "Test User")
        self._handle_login_result(success, message, "Belajar.ID")

    def login_github(self):
        """Handle GitHub login"""
        success, message = self.auth_manager.login_github("dev@github.com", "Developer User")
        self._handle_login_result(success, message, "GitHub")

    def login_microsoft(self):
        """Handle Microsoft login"""
        success, message = self.auth_manager.login_microsoft("worker@outlook.com", "Productivity User")
        self._handle_login_result(success, message, "Microsoft")

    def login_games(self):
        """Handle Games login"""
        success, message = self.auth_manager.login_games("gamer@steam.com", "Gamer User", "steam")
        self._handle_login_result(success, message, "Game Account")

    def _handle_login_result(self, success, message, provider):
        """Unified login result handler"""
        if success:
            QMessageBox.information(self, "Success", f"{provider} login successful!")
            self.login_successful.emit()
            self.accept()
        else:
            QMessageBox.warning(self, "Login Failed", message)


class RegisterDialog(QDialog):
    """Registration dialog"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        # Reuse parent's AuthManager when available
        self.auth_manager = getattr(parent, 'auth_manager', AuthManager())
        self.style_manager = StyleManager()
        self.animation_manager = AnimationManager()
        self.setWindowTitle("SINAUHUB - Register")
        self.setGeometry(100, 100, 450, 500)
        self.setup_ui()
        # Apply dark theme
        self.setStyleSheet(self.style_manager.get_dark_theme())
    
    def setup_ui(self):
        """Setup registration UI"""
        layout = QVBoxLayout()
        layout.setSpacing(12)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Title
        title = QLabel("Create Account")
        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #0095ff;")
        layout.addWidget(title)
        
        subtitle = QLabel("Join SINAUHUB Today")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("color: white; font-size: 10pt;")
        layout.addWidget(subtitle)
        
        layout.addSpacing(10)
        
        # Email
        email_label = QLabel("Email Address")
        email_label.setStyleSheet("color: white; font-weight: bold;")
        layout.addWidget(email_label)
        
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Enter your email")
        self.email_input.setMinimumHeight(38)
        layout.addWidget(self.email_input)
        
        # Username
        username_label = QLabel("Username")
        username_label.setStyleSheet("color: white; font-weight: bold;")
        layout.addWidget(username_label)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Choose a username")
        self.username_input.setMinimumHeight(38)
        layout.addWidget(self.username_input)
        
        # Full Name
        fullname_label = QLabel("Full Name")
        fullname_label.setStyleSheet("color: white; font-weight: bold;")
        layout.addWidget(fullname_label)
        
        self.fullname_input = QLineEdit()
        self.fullname_input.setPlaceholderText("Your full name (optional)")
        self.fullname_input.setMinimumHeight(38)
        layout.addWidget(self.fullname_input)
        
        # Password
        password_label = QLabel("Password")
        password_label.setStyleSheet("color: white; font-weight: bold;")
        layout.addWidget(password_label)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("At least 8 characters")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setMinimumHeight(38)
        layout.addWidget(self.password_input)
        
        # Confirm Password
        confirm_label = QLabel("Confirm Password")
        confirm_label.setStyleSheet("color: white; font-weight: bold;")
        layout.addWidget(confirm_label)
        
        self.confirm_password_input = QLineEdit()
        self.confirm_password_input.setPlaceholderText("Confirm your password")
        self.confirm_password_input.setEchoMode(QLineEdit.Password)
        self.confirm_password_input.setMinimumHeight(38)
        layout.addWidget(self.confirm_password_input)
        
        layout.addSpacing(10)
        
        # Buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)
        
        register_btn = QPushButton("Create Account")
        register_btn.setMinimumHeight(40)
        register_btn.clicked.connect(self.register)
        button_layout.addWidget(register_btn)
        
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setMinimumHeight(40)
        cancel_btn.setStyleSheet("""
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
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
        layout.addStretch()
        
        self.setLayout(layout)
    
    def showEvent(self, event):
        """Show event - apply fade-in animation"""
        super().showEvent(event)
        self.animation_manager.fade_in(self, duration=400)
    
    def register(self):
        """Handle registration"""
        email = self.email_input.text().strip()
        username = self.username_input.text().strip()
        fullname = self.fullname_input.text().strip()
        password = self.password_input.text()
        confirm_password = self.confirm_password_input.text()
        
        # Validation
        if not email or not username or not password:
            QMessageBox.warning(self, "Validation Error", "Email, username, and password are required")
            return
        
        if password != confirm_password:
            QMessageBox.warning(self, "Validation Error", "Passwords don't match")
            return
        
        success, message = self.auth_manager.register_local(email, username, password, fullname)
        
        if success:
            QMessageBox.information(self, "Success", message)
            self.accept()
        else:
            QMessageBox.warning(self, "Registration Failed", message)
