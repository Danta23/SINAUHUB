"""
Settings Window Module
Application settings and user profile customization
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTabWidget, QLabel,
                             QLineEdit, QTextEdit, QPushButton, QComboBox, QCheckBox,
                             QFileDialog, QMessageBox, QFrame, QScrollArea, QGroupBox,
                             QStackedWidget, QProgressBar, QGridLayout)
from PyQt5.QtCore import Qt, pyqtSignal, QSize, QRect
from PyQt5.QtGui import QFont, QPixmap, QIcon, QPainter, QColor, QBrush, QPen
from src.utils.visuals import FluidBackgroundWidget
import os
from src.auth import AuthManager
from src.utils import Database
from config import ASSETS_DIR

class SettingsSidebarItem(QPushButton):
    """Custom button for settings sidebar"""
    def __init__(self, icon_text, label, parent=None):
        super().__init__(parent)
        self.setCheckable(True)
        self.setFixedHeight(40)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(15, 0, 15, 0)
        layout.setSpacing(15)
        
        self.icon_label = QLabel(icon_text)
        self.icon_label.setStyleSheet("font-size: 16px; background: transparent;")
        
        self.text_label = QLabel(label)
        self.text_label.setStyleSheet("font-size: 13px; font-weight: 500; background: transparent;")
        
        layout.addWidget(self.icon_label)
        layout.addWidget(self.text_label)
        layout.addStretch()
        
        self.update_theme("dark") # Default

    def update_theme(self, theme):
        if theme == "light":
            color = "black"
            hover_bg = "rgba(0, 0, 0, 0.05)"
            checked_bg = "rgba(0, 0, 0, 0.1)"
            checked_color = "black"
        else:
            color = "white"
            hover_bg = "rgba(255, 255, 255, 0.05)"
            checked_bg = "rgba(255, 255, 255, 0.1)"
            checked_color = "white"

        self.setStyleSheet(f"""
            QPushButton {{
                background: transparent;
                border: none;
                border-radius: 5px;
                text-align: left;
                color: {color};
            }}
            QPushButton:hover {{
                background: {hover_bg};
            }}
            QPushButton:checked {{
                background: {checked_bg};
                color: {checked_color};
            }}
        """)
        self.text_label.setStyleSheet(f"font-size: 13px; font-weight: 500; background: transparent; color: {color};")
        self.icon_label.setStyleSheet(f"font-size: 16px; background: transparent; color: {color};")

class SettingsCard(QFrame):
    """Reusable card component for settings pages"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.update_theme("dark")

    def update_theme(self, theme):
        if theme == "light":
            bg = "rgba(0, 0, 0, 0.05)"
            border = "rgba(0, 0, 0, 0.1)"
        else:
            bg = "rgba(255, 255, 255, 0.05)"
            border = "rgba(255, 255, 255, 0.1)"
            
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {bg};
                border: 1px solid {border};
                border-radius: 10px;
            }}
        """)

class SettingsItem(QPushButton):
    """A single settings row item with icon, text, and arrow"""
    def __init__(self, icon_text, title, desc="", parent=None):
        super().__init__(parent)
        self.setFixedHeight(70)
        
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(15, 0, 20, 0)
        main_layout.setSpacing(15)
        
        # Icon Container (to center icon)
        self.icon_container = QWidget()
        self.icon_container.setFixedSize(40, 40)
        ic_layout = QVBoxLayout(self.icon_container)
        ic_layout.setContentsMargins(0, 0, 0, 0)
        self.icon_label = QLabel(icon_text)
        self.icon_label.setAlignment(Qt.AlignCenter)
        self.icon_label.setStyleSheet("font-size: 18px;")
        ic_layout.addWidget(self.icon_label)
        main_layout.addWidget(self.icon_container)
        
        # Text
        text_layout = QVBoxLayout()
        text_layout.setSpacing(0)
        text_layout.setAlignment(Qt.AlignVCenter)
        
        self.title_label = QLabel(title)
        self.title_label.setStyleSheet("font-size: 13px; font-weight: 500; color: white; background: transparent;")
        
        self.desc_label = QLabel(desc)
        self.desc_label.setStyleSheet("font-size: 11px; color: rgba(255, 255, 255, 0.5); background: transparent;")
        
        text_layout.addWidget(self.title_label)
        if desc:
            text_layout.addWidget(self.desc_label)
        
        main_layout.addLayout(text_layout)
        main_layout.addStretch()
        
        # Arrow
        self.arrow = QLabel("") # Segoe MDL2 Assets arrow
        self.arrow.setStyleSheet("font-family: 'Segoe MDL2 Assets'; font-size: 10px; color: rgba(255, 255, 255, 0.3);")
        main_layout.addWidget(self.arrow)
        self.update_theme("dark")

    def update_theme(self, theme):
        if theme == "light":
            bg = "rgba(0, 0, 0, 0.03)"
            border = "rgba(0, 0, 0, 0.05)"
            hover_bg = "rgba(0, 0, 0, 0.08)"
            hover_border = "rgba(0, 0, 0, 0.1)"
            press_bg = "rgba(0, 0, 0, 0.05)"
            t_color = "black"
            d_color = "rgba(0, 0, 0, 0.5)"
            icon_color = "black"
            arrow_color = "rgba(0, 0, 0, 0.3)"
        else:
            bg = "rgba(255, 255, 255, 0.03)"
            border = "rgba(255, 255, 255, 0.05)"
            hover_bg = "rgba(255, 255, 255, 0.08)"
            hover_border = "rgba(255, 255, 255, 0.1)"
            press_bg = "rgba(255, 255, 255, 0.05)"
            t_color = "white"
            d_color = "rgba(255, 255, 255, 0.5)"
            icon_color = "white"
            arrow_color = "rgba(255, 255, 255, 0.3)"

        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {bg};
                border: 1px solid {border};
                border-radius: 8px;
                text-align: left;
            }}
            QPushButton:hover {{
                background-color: {hover_bg};
                border: 1px solid {hover_border};
            }}
            QPushButton:pressed {{
                background-color: {press_bg};
            }}
        """)
        self.title_label.setStyleSheet(f"font-size: 13px; font-weight: 500; color: {t_color}; background: transparent;")
        self.desc_label.setStyleSheet(f"font-size: 11px; color: {d_color}; background: transparent;")
        self.icon_label.setStyleSheet(f"font-size: 18px; color: {icon_color}; background: transparent;")
        self.arrow.setStyleSheet(f"font-family: 'Segoe MDL2 Assets'; font-size: 10px; color: {arrow_color}; background: transparent;")

class ProfileEditorDialog(QMessageBox):
    """Custom dialog for editing profile info"""
    def __init__(self, user, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Edit Profil")
        self.setStyleSheet("background-color: #202020; color: white;")
        
        # We'll use a standard layout but customize the content
        self.layout = QVBoxLayout()
        
        self.username_input = QLineEdit(user.username)
        self.fullname_input = QLineEdit(user.full_name or "")
        self.bio_input = QTextEdit(user.bio or "")
        
        for inp in [self.username_input, self.fullname_input, self.bio_input]:
            inp.setStyleSheet("""
                background: #333; border: 1px solid #444; border-radius: 4px; padding: 8px; color: white;
            """)
        
        # Note: QMessageBox is a bit restricted, so technically we should use QDialog
        # but for speed let's just make it a simple QDialog if I can.
        # Actually I'll use a QDialog for better control.

from PyQt5.QtWidgets import QDialog

class ProfileEditor(QDialog):
    def __init__(self, user, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Edit Profil")
        self.setFixedWidth(400)
        self.setStyleSheet("background-color: #2b2b2b; color: white;")
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        layout.addWidget(QLabel("Username"))
        self.username_input = QLineEdit(user.username)
        layout.addWidget(self.username_input)
        
        layout.addWidget(QLabel("Nama Lengkap"))
        self.fullname_input = QLineEdit(user.full_name or "")
        layout.addWidget(self.fullname_input)
        
        layout.addWidget(QLabel("Bio"))
        self.bio_input = QTextEdit(user.bio or "")
        self.bio_input.setMaximumHeight(80)
        layout.addWidget(self.bio_input)
        
        for inp in [self.username_input, self.fullname_input, self.bio_input]:
            inp.setStyleSheet("background: #3c3c3c; border: 1px solid #555; border-radius: 5px; padding: 10px; color: white;")
            
        btn_layout = QHBoxLayout()
        save_btn = QPushButton("Simpan")
        save_btn.setStyleSheet("background: #0078d4; color: white; padding: 10px; border-radius: 5px; font-weight: bold;")
        save_btn.clicked.connect(self.accept)
        
        cancel_btn = QPushButton("Batal")
        cancel_btn.setStyleSheet("background: #444; color: white; padding: 10px; border-radius: 5px;")
        cancel_btn.clicked.connect(self.reject)
        
        btn_layout.addWidget(save_btn)
        layout.addLayout(btn_layout)

class SettingsPage(QWidget):
    """Base class for settings pages"""
    def __init__(self, title, parent=None):
        super().__init__(parent)
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(30, 30, 30, 30)
        self.layout.setSpacing(20)
        
        self.header = QLabel(title)
        self.header.setStyleSheet("font-size: 28px; font-weight: bold; color: white;")
        self.layout.addWidget(self.header)
        
        self.content_area = QWidget()
        self.content_layout = QVBoxLayout(self.content_area)
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.content_layout.setSpacing(10)
        
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.NoFrame)
        self.scroll.setStyleSheet("background: transparent;")
        self.scroll.setWidget(self.content_area)
        
        self.layout.addWidget(self.scroll)

    def update_theme(self, theme):
        if theme == "light":
            t_color = "black"
        else:
            t_color = "white"
            
        self.header.setStyleSheet(f"font-size: 28px; font-weight: bold; color: {t_color};")
        
        # Update all children that have update_theme
        for child in self.content_area.findChildren(QWidget):
            if hasattr(child, 'update_theme'):
                child.update_theme(theme)

class HomePage(SettingsPage):
    """Beranda (Home) Settings Page"""
    def __init__(self, auth_manager, parent_window, parent=None):
        super().__init__("Beranda", parent)
        self.auth_manager = auth_manager
        self.parent_window = parent_window
        self.setup_page()
        
    def setup_page(self):
        # Top Computer Info Section
        pc_info = QHBoxLayout()
        self.avatar_label = QLabel()
        self.avatar_label.setFixedSize(80, 80)
        if hasattr(self.parent_window, 'load_avatar_preview'):
            self.parent_window.load_avatar_preview(self.avatar_label)
        pc_info.addWidget(self.avatar_label)
        
        pc_text = QVBoxLayout()
        user = self.auth_manager.current_user
        self.name_lbl = QLabel(user.full_name or user.username)
        self.name_lbl.setStyleSheet("font-size: 20px; font-weight: bold; color: white;")
        self.email_lbl = QLabel(user.email)
        self.email_lbl.setStyleSheet("color: rgba(255,255,255,0.6);")
        pc_text.addWidget(self.name_lbl)
        pc_text.addWidget(self.email_lbl)
        pc_info.addLayout(pc_text)
        pc_info.addStretch()
        
        pc_card = SettingsCard()
        pc_card.setLayout(pc_info)
        pc_card.setFixedHeight(120)
        self.content_layout.addWidget(pc_card)
        
        # Recommended Settings
        self.rec_label = QLabel("Pengaturan yang disarankan")
        self.rec_label.setStyleSheet("font-weight: bold; color: white; margin-top: 10px;")
        self.content_layout.addWidget(self.rec_label)
        
        rec_card = SettingsCard()
        rl = QVBoxLayout(rec_card)
        self.status_lbl = QLabel("Semua sistem berfungsi normal")
        self.status_lbl.setStyleSheet("color: white;")
        rl.addWidget(self.status_lbl)
        self.content_layout.addWidget(rec_card)
        
        # Cloud Storage
        cloud_card = SettingsCard()
        cl = QVBoxLayout(cloud_card)
        cl.setContentsMargins(20, 15, 20, 15)
        
        ch = QHBoxLayout()
        self.cloud_title = QLabel("☁️ Penyimpanan cloud")
        self.cloud_title.setStyleSheet("color: white; font-weight: bold;")
        ch.addWidget(self.cloud_title)
        ch.addStretch()
        self.cloud_stat = QLabel("6,3 GB / 5 GB")
        self.cloud_stat.setStyleSheet("color: white;")
        ch.addWidget(self.cloud_stat)
        cl.addLayout(ch)
        
        self.cloud_progress = QProgressBar()
        self.cloud_progress.setValue(76)
        self.cloud_progress.setStyleSheet("""
            QProgressBar { background: rgba(255,255,255,0.1); border: none; height: 6px; border-radius: 3px; }
            QProgressBar::chunk { background: #ff5252; border-radius: 3px; }
        """)
        cl.addWidget(self.cloud_progress)
        
        self.content_layout.addWidget(cloud_card)
        self.content_layout.addStretch()
        self.update_theme("dark")

    def update_theme(self, theme):
        super().update_theme(theme)
        if theme == "light":
            t_color = "black"
            sub_color = "black"
            prog_bg = "rgba(0,0,0,0.1)"
        else:
            t_color = "white"
            sub_color = "white"
            prog_bg = "rgba(255,255,255,0.1)"
            
        self.name_lbl.setStyleSheet(f"font-size: 20px; font-weight: bold; color: {t_color};")
        self.email_lbl.setStyleSheet(f"color: {sub_color};")
        self.rec_label.setStyleSheet(f"font-weight: bold; color: {t_color}; margin-top: 10px;")
        self.status_lbl.setStyleSheet(f"color: {t_color};")
        self.cloud_title.setStyleSheet(f"color: {t_color}; font-weight: bold;")
        self.cloud_stat.setStyleSheet(f"color: {t_color};")
        
        self.cloud_progress.setStyleSheet(f"""
            QProgressBar {{ background: {prog_bg}; border: none; height: 6px; border-radius: 3px; }}
            QProgressBar::chunk {{ background: #ff5252; border-radius: 3px; }}
        """)

    def update_avatar(self):
        if hasattr(self.parent_window, 'load_avatar_preview'):
            self.parent_window.load_avatar_preview(self.avatar_label)

class PersonalisasiPage(SettingsPage):
    """Personalization Settings Page"""
    def __init__(self, auth_manager, parent_window, parent=None):
        super().__init__("Personalisasi", parent)
        self.auth_manager = auth_manager
        self.parent_window = parent_window
        self.setup_page()
        
    def setup_page(self):
        self.theme_label = QLabel("Pilih tema yang akan diterapkan")
        self.theme_label.setStyleSheet("color: white; font-weight: bold;")
        self.content_layout.addWidget(self.theme_label)
        
        grid = QGridLayout()
        # Theme Thumbnails
        themes = [
            ("Dark", "#1a1a1a"), ("Light", "#f0f0f0"), 
            ("Blue", "#106ebe"), ("Green", "#27ae60"),
            ("Purple", "#8e44ad"), ("Red", "#c0392b")
        ]
        self.theme_name_labels = []
        for i, (name, color) in enumerate(themes):
            btn = QPushButton()
            btn.setFixedSize(120, 80)
            btn.setStyleSheet(f"background: {color}; border: 2px solid rgba(255,255,255,0.1); border-radius: 5px;")
            btn.setCursor(Qt.PointingHandCursor)
            btn.clicked.connect(lambda checked, t=name.lower(): self.parent_window.on_theme_changed(t))
            grid.addWidget(btn, i // 3, i % 3)
            
            label = QLabel(name)
            label.setAlignment(Qt.AlignCenter)
            label.setStyleSheet("color: rgba(255,255,255,0.6); font-size: 10px;")
            grid.addWidget(label, (i // 3) * 2 + 1, i % 3)
            self.theme_name_labels.append(label)
            
        self.content_layout.addLayout(grid)
        self.update_theme("dark")

    def update_theme(self, theme):
        super().update_theme(theme)
        if theme == "light":
            t_color = "black"
            sub_color = "black"
        else:
            t_color = "white"
            sub_color = "white"

        self.theme_label.setStyleSheet(f"color: {t_color}; font-weight: bold;")
        for label in self.theme_name_labels:
            label.setStyleSheet(f"color: {sub_color}; font-size: 10px;")

class AccountPage(SettingsPage):
    """Account Settings Page"""
    def __init__(self, auth_manager, parent_window, parent=None):
        super().__init__("Akun", parent)
        self.auth_manager = auth_manager
        self.parent_window = parent_window
        self.setup_page()
        
    def setup_page(self):
        user = self.auth_manager.current_user
        
        user_info = QHBoxLayout()
        self.avatar_label = QLabel()
        self.avatar_label.setFixedSize(80, 80)
        if hasattr(self.parent_window, 'load_avatar_preview'):
            self.parent_window.load_avatar_preview(self.avatar_label)
        user_info.addWidget(self.avatar_label)
        
        ut = QVBoxLayout()
        self.name_lbl = QLabel(user.full_name or user.username)
        self.name_lbl.setStyleSheet("font-size: 20px; font-weight: bold; color: white;")
        self.email_lbl = QLabel(user.email)
        self.email_lbl.setStyleSheet("color: rgba(255,255,255,0.6);")
        ut.addWidget(self.name_lbl)
        ut.addWidget(self.email_lbl)
        user_info.addLayout(ut)
        user_info.addStretch()
        
        self.content_layout.addLayout(user_info)
        
        # Storage Card
        storage_card = SettingsCard()
        sl = QVBoxLayout(storage_card)
        sl.setContentsMargins(20, 15, 20, 15)
        ch = QHBoxLayout()
        self.cloud_title = QLabel("☁️ Cloud storage")
        self.cloud_title.setStyleSheet("color: white; font-weight: bold;")
        ch.addWidget(self.cloud_title)
        ch.addStretch()
        self.cloud_stat = QLabel("6,3 GB / 5 GB")
        self.cloud_stat.setStyleSheet("color: white;")
        ch.addWidget(self.cloud_stat)
        sl.addLayout(ch)
        
        self.cloud_progress = QProgressBar()
        self.cloud_progress.setValue(100)
        self.cloud_progress.setStyleSheet("""
            QProgressBar { background: rgba(255,255,255,0.1); border: none; height: 6px; border-radius: 3px; }
            QProgressBar::chunk { background: #3498db; border-radius: 3px; }
        """)
        sl.addWidget(self.cloud_progress)
        self.content_layout.addWidget(storage_card)
        
        # Actions
        self.info_item = SettingsItem("👤", "Info Anda", "Foto profil, akun, administrator")
        self.info_item.clicked.connect(self.parent_window.open_profile_editor)
        self.content_layout.addWidget(self.info_item)
        
        self.pass_item = SettingsItem("🔑", "Password", "Ubah kata sandi dan keamanan")
        self.pass_item.clicked.connect(lambda: QMessageBox.information(self, "Keamanan", "Fitur ubah sandi akan segera hadir di sini!"))
        self.content_layout.addWidget(self.pass_item)
        
        self.logout_btn = QPushButton("Keluar (Logout)")
        self.logout_btn.setFixedHeight(40)
        self.logout_btn.setStyleSheet("""
            QPushButton {
                background: rgba(255, 82, 82, 0.1);
                color: #ff5252;
                border: 1px solid rgba(255, 82, 82, 0.3);
                border-radius: 8px;
                font-weight: bold;
                margin-top: 20px;
            }
            QPushButton:hover {
                background: rgba(255, 82, 82, 0.2);
            }
        """)
        self.logout_btn.clicked.connect(self.parent_window.logout)
        self.content_layout.addWidget(self.logout_btn)
        
        self.content_layout.addStretch()
        self.update_theme("dark")

    def update_theme(self, theme):
        super().update_theme(theme)
        if theme == "light":
            t_color = "black"
            sub_color = "black"
            prog_bg = "rgba(0,0,0,0.1)"
        else:
            t_color = "white"
            sub_color = "white"
            prog_bg = "rgba(255,255,255,0.1)"
            
        self.name_lbl.setStyleSheet(f"font-size: 20px; font-weight: bold; color: {t_color};")
        self.email_lbl.setStyleSheet(f"color: {sub_color};")
        self.cloud_title.setStyleSheet(f"color: {t_color}; font-weight: bold;")
        self.cloud_stat.setStyleSheet(f"color: {t_color};")
        
        self.cloud_progress.setStyleSheet(f"""
            QProgressBar {{ background: {prog_bg}; border: none; height: 6px; border-radius: 3px; }}
            QProgressBar::chunk {{ background: #3498db; border-radius: 3px; }}
        """)
        
        self.info_item.update_theme(theme)
        self.pass_item.update_theme(theme)

    def update_avatar(self):
        if hasattr(self.parent_window, 'load_avatar_preview'):
            self.parent_window.load_avatar_preview(self.avatar_label)

class SettingsWindow(QWidget):
    """Revamped Modern Settings Window"""
    
    theme_changed = pyqtSignal(str)
    user_updated = pyqtSignal()
    
    def __init__(self, parent=None, auth_manager: AuthManager = None):
        super().__init__(parent)
        self.auth_manager = auth_manager or AuthManager()
        self.db = Database()
        self.setWindowTitle("Settings")
        self.setMinimumSize(940, 600)
        self.setup_ui()
        
    def setup_ui(self):
        self.root_layout = QVBoxLayout(self)
        self.root_layout.setContentsMargins(0, 0, 0, 0)
        self.root_layout.setSpacing(0)
        
        self.bg = FluidBackgroundWidget(self, blob_count=6)
        self.root_layout.addWidget(self.bg)
        
        self.main_layout = QHBoxLayout(self.bg)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        # Sidebar
        self.sidebar = QWidget()
        self.sidebar.setFixedWidth(280)
        self.sidebar.setStyleSheet("background-color: rgba(0, 0, 0, 0.2); border-right: 1px solid rgba(255,255,255,0.05);")
        
        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setContentsMargins(10, 20, 10, 20)
        sidebar_layout.setSpacing(5)
        
        # User Mini Info in Sidebar
        user_mini = QHBoxLayout()
        ua = QLabel()
        ua.setFixedSize(40, 40)
        ua.setStyleSheet("background: #444; border-radius: 20px;")
        user_mini.addWidget(ua)
        ul = QVBoxLayout()
        self.un = QLabel(self.auth_manager.current_user.username if self.auth_manager.current_user else "User")
        self.un.setStyleSheet("font-weight: bold; color: white; background: transparent;")
        self.ue = QLabel(self.auth_manager.current_user.email if self.auth_manager.current_user else "")
        self.ue.setStyleSheet("font-size: 10px; color: white; background: transparent;")
        ul.addWidget(self.un)
        ul.addWidget(self.ue)
        user_mini.addLayout(ul)
        sidebar_layout.addLayout(user_mini)
        sidebar_layout.addSpacing(20)
        
        # Search Box
        self.search = QLineEdit()
        self.search.setPlaceholderText("Temukan pengaturan")
        self.search.setStyleSheet("""
            QLineEdit {
                background: rgba(255,255,255,0.05);
                border: 1px solid rgba(255,255,255,0.1);
                border-radius: 5px;
                padding: 8px 10px;
                color: white;
                margin-bottom: 15px;
            }
        """)
        sidebar_layout.addWidget(self.search)
        
        # Sidebar Items
        self.nav_items = []
        categories = [
            ("🏠", "Beranda", HomePage),
            ("🖌️", "Personalisasi", PersonalisasiPage),
            ("👤", "Akun", AccountPage),
        ]
        
        for icon, name, page_cls in categories:
            btn = SettingsSidebarItem(icon, name)
            btn.clicked.connect(lambda checked, c=name: self.on_nav_clicked(c))
            sidebar_layout.addWidget(btn)
            self.nav_items.append((name, btn, page_cls))
            
        sidebar_layout.addStretch()
        self.main_layout.addWidget(self.sidebar)
        
        # Content Area (Stacked Widget)
        self.content_stack = QStackedWidget()
        self.main_layout.addWidget(self.content_stack)
        
        # Initialize Pages
        self.pages = {}
        for name, btn, page_cls in self.nav_items:
            if page_cls:
                page = page_cls(self.auth_manager, self)
                self.pages[name] = page
                self.content_stack.addWidget(page)
        
        # Default Selection
        if self.nav_items:
            self.on_nav_clicked("Beranda")
            
    def on_nav_clicked(self, category_name):
        for name, btn, _ in self.nav_items:
            btn.setChecked(name == category_name)
            
        if category_name in self.pages:
            self.content_stack.setCurrentWidget(self.pages[category_name])

    def open_profile_editor(self):
        """Open the profile editor dialog"""
        user = self.auth_manager.current_user
        if not user: return
        
        dialog = ProfileEditor(user, self)
        if dialog.exec_():
            username = dialog.username_input.text()
            full_name = dialog.fullname_input.text()
            bio = dialog.bio_input.toPlainText()
            
            if self.save_settings(username, full_name, bio):
                # Refresh all pages
                for page in self.pages.values():
                    if hasattr(page, 'setup_page'):
                        # Refresh content
                        while page.content_layout.count():
                            item = page.content_layout.takeAt(0)
                            if item.widget():
                                item.widget().deleteLater()
                        page.setup_page()
                QMessageBox.information(self, "Success", "Profil diperbarui!")

    def load_avatar_preview(self, label):
        """Load and display avatar preview on a given label"""
        if self.auth_manager.current_user and self.auth_manager.current_user.avatar_path:
            avatar_path = self.auth_manager.current_user.avatar_path
            if os.path.exists(avatar_path):
                pixmap = QPixmap(avatar_path)
                scaled_pixmap = pixmap.scaled(label.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
                
                # Create circular mask
                out_img = QPixmap(label.size())
                out_img.fill(Qt.transparent)
                painter = QPainter(out_img)
                painter.setRenderHint(QPainter.Antialiasing)
                brush = QBrush(scaled_pixmap)
                painter.setBrush(brush)
                painter.setPen(Qt.NoPen)
                painter.drawEllipse(0, 0, label.width(), label.height())
                painter.end()
                
                label.setPixmap(out_img)
                return
        
        # Default avatar
        label.setText("👤")
        label.setStyleSheet("background-color: #444; color: #888; border-radius: 40px; font-size: 32px;")
    
    def change_avatar(self):
        """Change user avatar"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Avatar", "", "Image Files (*.png *.jpg *.jpeg);;All Files (*)"
        )
        
        if file_path:
            try:
                img = Image.open(file_path)
                img.thumbnail((400, 400))
                
                avatar_dir = os.path.join(ASSETS_DIR, "images", "avatars")
                os.makedirs(avatar_dir, exist_ok=True)
                
                avatar_filename = f"{self.auth_manager.current_user_id}_avatar.png"
                avatar_path = os.path.join(avatar_dir, avatar_filename)
                img.save(avatar_path)
                
                self.auth_manager.current_user.avatar_path = avatar_path
                self.user_updated.emit()
                
                # Refresh all pages showing avatar
                for name in ["Beranda", "Akun"]:
                    if name in self.pages:
                        if hasattr(self.pages[name], 'update_avatar'):
                            self.pages[name].update_avatar()
                
                QMessageBox.information(self, "Success", "Avatar updated successfully!")
            except Exception as e:
                QMessageBox.warning(self, "Error", f"Failed to update avatar: {str(e)}")
    
    def save_settings(self, username, full_name, bio):
        """Save settings from profile page"""
        try:
            self.auth_manager.update_user_profile(
                username=username,
                full_name=full_name,
                bio=bio
            )
            self.user_updated.emit()
            return True
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to save profile: {str(e)}")
            return False
            
    def on_theme_changed(self, theme):
        """Emit theme change signal"""
        self.theme_changed.emit(theme)
        
    def update_theme(self, theme):
        """Update window theme and propagate to items"""
        if theme == "light":
            self.bg.bg_color = QColor(240, 240, 245)
            self.sidebar.setStyleSheet("background-color: rgba(0, 0, 0, 0.08); border-right: 1px solid rgba(0, 0, 0, 0.05);")
            self.un.setStyleSheet("font-weight: bold; color: black; background: transparent;")
            self.ue.setStyleSheet("font-size: 10px; color: black; background: transparent;")
            self.search.setStyleSheet("""
                QLineEdit {
                    background: rgba(0,0, 0, 0.05);
                    border: 1px solid rgba(0, 0, 0, 0.1);
                    border-radius: 5px;
                    padding: 8px 10px;
                    color: black;
                    margin-bottom: 15px;
                }
            """)
        else:
            self.bg.bg_color = QColor(10, 15, 30)
            self.sidebar.setStyleSheet("background-color: rgba(30,30,30, 0.5); border-right: 1px solid rgba(255,255,255,0.05);")
            self.un.setStyleSheet("font-weight: bold; color: white; background: transparent;")
            self.ue.setStyleSheet("font-size: 10px; color: white; background: transparent;")
            self.search.setStyleSheet("""
                QLineEdit {
                    background: rgba(255, 255, 255, 0.05);
                    border: 1px solid rgba(255, 255, 255, 0.1);
                    border-radius: 5px;
                    padding: 8px 10px;
                    color: white;
                    margin-bottom: 15px;
                }
            """)
        
        # Update Nav Items
        for _, btn, _ in self.nav_items:
            btn.update_theme(theme)
            
        # Update Pages
        for page in self.pages.values():
            page.update_theme(theme)

    def logout(self):
        self.auth_manager.logout()
        self.close()
