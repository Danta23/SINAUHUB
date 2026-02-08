"""
Main Window Module
Main application window that hosts all components
"""

from PyQt5.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, 
                             QStackedWidget, QMessageBox, QPushButton)
from PyQt5.QtCore import Qt, pyqtSignal, QEasingCurve
from PyQt5.QtGui import QIcon, QFont
from src.ui.sidebar import Sidebar
from src.ui.dashboard import Dashboard
from src.ui.settings import SettingsWindow
from src.ui.login_dialog import LoginDialog
from src.ui.two_fa_dialog import TwoFADialog
from src.ui.social_feed import SocialFeed
from src.ui.creator_tools import CreatorTools
from src.ui.emading import EMading
from src.modules.ejajan.ui.marketplace import MarketplaceView
from src.modules.games.launcher import GameLauncher
from src.modules.utilities.hub import UtilitiesHub
from src.modules.utilities.calculator import Calculator
from src.auth import AuthManager
from src.resources import StyleManager
from src.utils.animations import AnimationManager
from config import APP_NAME, APP_VERSION, WINDOW_WIDTH, WINDOW_HEIGHT, SIDEBAR_WIDTH


class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"{APP_NAME} v{APP_VERSION}")
        self.setGeometry(100, 100, WINDOW_WIDTH, WINDOW_HEIGHT)
        
        self.auth_manager = AuthManager()
        self.style_manager = StyleManager()
        self.animation_manager = AnimationManager()
        self.current_theme = "dark"
        
        # Apply dark theme by default
        self.setStyleSheet(self.style_manager.get_dark_theme())
        
        # Check if user is logged in
        if self.auth_manager.current_user:
            self.setup_main_ui()
        else:
            self.show_login()
    
    def show_login(self):
        """Show login dialog"""
        login_dialog = LoginDialog(self)
        login_dialog.login_successful.connect(self.on_login_successful)
        
        if login_dialog.exec_() == LoginDialog.Accepted:
            # Check if 2FA is needed
            if self.auth_manager.current_user.two_fa_enabled:
                self.request_2fa()
            else:
                self.setup_main_ui()
        else:
            # User cancelled login
            self.close()
    
    def request_2fa(self):
        """Request 2FA verification"""
        # Request 2FA code
        success, message = self.auth_manager.request_2fa()
        
        if success:
            # Show 2FA dialog
            twofa_dialog = TwoFADialog(self, self.auth_manager)
            twofa_dialog.verification_complete.connect(self.setup_main_ui)
            
            if twofa_dialog.exec_() != TwoFADialog.Accepted:
                # 2FA failed or cancelled
                self.show_login()
        else:
            QMessageBox.warning(self, "2FA Error", message)
            self.show_login()
    
    def on_login_successful(self):
        """Handle successful login"""
        if self.auth_manager.current_user.two_fa_enabled:
            self.request_2fa()
        else:
            self.setup_main_ui()
    
    def setup_main_ui(self):
        """Setup main application UI with Floating Sidebar"""
        # Central widget
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        
        self.main_layout = QHBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        # Content area (stacked widget for multiple pages)
        self.content_stack = QStackedWidget()
        self.main_layout.addWidget(self.content_stack)
        
        # Sidebar (Initialized as child of central_widget for floating)
        self.sidebar = Sidebar(self.central_widget)
        self.sidebar.dashboard_clicked.connect(self.show_dashboard)
        self.sidebar.feed_clicked.connect(self.show_feed)
        self.sidebar.ejajan_clicked.connect(self.show_ejajan_marketplace)
        self.sidebar.utilities_clicked.connect(self.show_utilities)
        self.sidebar.mading_clicked.connect(self.show_mading)
        self.sidebar.games_clicked.connect(self.show_games_launcher)
        self.sidebar.profile_settings_clicked.connect(self.show_profile_settings)
        self.sidebar.logout_clicked.connect(self.handle_logout)
        
        # Hamburger Menu Button (Floating)
        self.menu_btn = QPushButton("☰", self.central_widget)
        self.menu_btn.setFixedSize(45, 45)
        self.menu_btn.move(20, 20)
        self.menu_btn.setCursor(Qt.PointingHandCursor)
        self.menu_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(255, 255, 255, 0.1);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 12px;
                color: white;
                font-size: 20px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.2);
            }
        """)
        self.menu_btn.clicked.connect(self.toggle_sidebar)
        
        # Sidebar State
        self.sidebar_visible = False
        self.sidebar.move(-SIDEBAR_WIDTH - 20, 10) # Start off-screen
        self.sidebar.setFixedHeight(self.height() - 20)
        
        # Dashboard page
        self.dashboard_page = Dashboard(auth_manager=self.auth_manager)
        self.dashboard_page.ejajan_clicked.connect(self.show_ejajan_marketplace)
        self.dashboard_page.games_clicked.connect(self.show_games_launcher)
        self.dashboard_page.calculator_clicked.connect(self.show_calculator)
        self.content_stack.addWidget(self.dashboard_page)
        
        # E-Jajan Page
        self.ejajan_page = MarketplaceView(theme=self.current_theme)
        self.content_stack.addWidget(self.ejajan_page)
        
        # Games Launcher
        self.games_launcher = GameLauncher(self)
        self.content_stack.addWidget(self.games_launcher)
        
        # Calculator
        self.calculator = Calculator()
        self.content_stack.addWidget(self.calculator)
        
        # Social Feed Page
        self.feed_page = SocialFeed()
        self.content_stack.addWidget(self.feed_page)
        
        # Utilities Hub Page
        self.utilities_hub = UtilitiesHub(self)
        self.content_stack.addWidget(self.utilities_hub)
        
        # E-Mading Page
        self.mading_page = EMading()
        self.content_stack.addWidget(self.mading_page)
        
        # Settings page
        self.settings_page = SettingsWindow(auth_manager=self.auth_manager)
        self.settings_page.theme_changed.connect(self.change_theme)
        self.settings_page.user_updated.connect(self.on_user_updated)
        self.content_stack.addWidget(self.settings_page)
        
        # Apply theme
        self.apply_theme(self.current_theme)
        self.show_dashboard()
        self.showMaximized()
        
        # Raise UI components above content
        self.sidebar.raise_()
        self.menu_btn.raise_()

    def toggle_sidebar(self):
        """Toggle floating sidebar with smooth animation"""
        start_x = self.sidebar.x()
        end_x = 10 if not self.sidebar_visible else -SIDEBAR_WIDTH - 20
        
        # Fix height in case of window resize
        self.sidebar.setFixedHeight(self.central_widget.height() - 20)
        
        self.sidebar_anim = self.animation_manager.slide_from_left(
            self.sidebar, start_x, end_x, duration=400,
            easing=QEasingCurve.OutQuint
        )
        self.sidebar_anim.start()
        self.sidebar_visible = not self.sidebar_visible
        
        # Update menu button icon/style
        self.menu_btn.setText("✕" if self.sidebar_visible else "☰")

    def resizeEvent(self, event):
        """Handle window resize to keep sidebar height correct"""
        if hasattr(self, 'sidebar'):
            self.sidebar.setFixedHeight(self.central_widget.height() - 20)
        super().resizeEvent(event)

    def show_dashboard(self):
        """Show dashboard page and hide sidebar"""
        self.content_stack.setCurrentWidget(self.dashboard_page)
        if self.sidebar_visible: self.toggle_sidebar()
        
    def show_ejajan_marketplace(self):
        """Show E-Jajan marketplace"""
        self.content_stack.setCurrentWidget(self.ejajan_page)
        if self.sidebar_visible: self.toggle_sidebar()
        
    def show_games_launcher(self):
        """Show Games Launcher"""
        self.content_stack.setCurrentWidget(self.games_launcher)
        if self.sidebar_visible: self.toggle_sidebar()
        
    def show_calculator(self):
        """Show Calculator"""
        self.content_stack.setCurrentWidget(self.calculator)
        if self.sidebar_visible: self.toggle_sidebar()
        
    def show_feed(self):
        """Show Social Feed"""
        self.content_stack.setCurrentWidget(self.feed_page)
        if self.sidebar_visible: self.toggle_sidebar()
        
    def show_utilities(self):
        """Show Utilities Hub"""
        self.content_stack.setCurrentWidget(self.utilities_hub)
        if self.sidebar_visible: self.toggle_sidebar()
        
    def show_mading(self):
        """Show E-Mading"""
        self.content_stack.setCurrentWidget(self.mading_page)
        if self.sidebar_visible: self.toggle_sidebar()
        
    def launch_game(self, game_widget, title):
        """Helper to launch a specific game widget"""
        self.content_stack.addWidget(game_widget)
        self.content_stack.setCurrentWidget(game_widget)
        
        # Apply current theme to the new widget
        if hasattr(game_widget, 'update_theme'):
            game_widget.update_theme(self.current_theme)
    
    def show_profile_settings(self):
        """Show Profile & Settings page"""
        self.content_stack.setCurrentWidget(self.settings_page)
        if self.sidebar_visible: self.toggle_sidebar()
    
    def handle_logout(self):
        """Handle logout"""
        reply = QMessageBox.question(
            self, "Logout", "Are you sure you want to logout?",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.auth_manager.logout()
            self.close()
            window = MainWindow()
            window.show()
    
    def change_theme(self, theme: str):
        """Change application theme"""
        self.current_theme = theme
        self.apply_theme(theme)
    
    def apply_theme(self, theme: str):
        """Apply theme stylesheet"""
        if theme == "dark":
            stylesheet = self.style_manager.get_dark_theme()
            self.menu_btn.setStyleSheet(self.menu_btn.styleSheet().replace("color: black;", "color: white;"))
        else:
            stylesheet = self.style_manager.get_light_theme()
            self.menu_btn.setStyleSheet(self.menu_btn.styleSheet().replace("color: white;", "color: black;"))
        
        self.setStyleSheet(stylesheet)
        self.sidebar.update_theme(theme)
        
        if hasattr(self, 'dashboard_page'):
            self.dashboard_page.update_theme(theme)
        if hasattr(self, 'ejajan_page'):
            self.ejajan_page.update_theme(theme)
        if hasattr(self, 'feed_page'):
            self.feed_page.update_theme(theme)
        if hasattr(self, 'utilities_hub') and hasattr(self.utilities_hub, 'update_theme'):
            self.utilities_hub.update_theme(theme)
        if hasattr(self, 'mading_page'):
            self.mading_page.update_theme(theme)
        if hasattr(self, 'settings_page'):
            self.settings_page.update_theme(theme)
        if hasattr(self, 'games_launcher'):
            self.games_launcher.update_theme(theme)
            
        # Update all widgets in content stack (including launched games)
        for i in range(self.content_stack.count()):
            widget = self.content_stack.widget(i)
            if hasattr(widget, 'update_theme'):
                widget.update_theme(theme)
    
    def on_user_updated(self):
        """Handle user update"""
        pass
