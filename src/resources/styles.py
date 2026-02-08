"""
Styles Management Module
Handles application themes (Dark/Light mode)
"""

import os
from config import ASSETS_DIR, DEFAULT_THEME


class StyleManager:
    """Manages application styles and themes"""
    
    DARK_THEME = "dark"
    LIGHT_THEME = "light"
    
    def __init__(self):
        self.current_theme = DEFAULT_THEME
        self.themes_dir = os.path.join(ASSETS_DIR, "themes")
        self._ensure_themes_exist()
    
    def _ensure_themes_exist(self):
        """Ensure theme files exist"""
        os.makedirs(self.themes_dir, exist_ok=True)
    
    def get_dark_theme(self) -> str:
        """Get dark theme stylesheet"""
        return self._get_theme_stylesheet(self.DARK_THEME)
    
    def get_light_theme(self) -> str:
        """Get light theme stylesheet"""
        return self._get_theme_stylesheet(self.LIGHT_THEME)
    
    def _get_theme_stylesheet(self, theme: str) -> str:
        """Get theme stylesheet from file or return default"""
        theme_file = os.path.join(self.themes_dir, f"{theme}.qss")
        
        if os.path.exists(theme_file):
            try:
                with open(theme_file, 'r') as f:
                    return f.read()
            except Exception:
                pass
        
        # Return default stylesheet if file doesn't exist
        if theme == self.DARK_THEME:
            return self._get_default_dark_stylesheet()
        else:
            return self._get_default_light_stylesheet()
    
    @staticmethod
    def _get_default_dark_stylesheet() -> str:
        """Default dark theme stylesheet with Liquid Glass design"""
        return """
        QMainWindow, QWidget {
            background-color: #0a0a0a;
            color: #ffffff;
            font-family: 'Segoe UI', 'SF Pro Display', Roboto, sans-serif;
        }
        
        /* Glass Card Utility Class */
        QFrame[class="glass-card"] {
            background-color: rgba(45, 45, 45, 0.6);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 15px;
        }
        
        QDialog {
            background-color: rgba(15, 15, 15, 0.9);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 12px;
        }
        
        QMenuBar {
            background-color: rgba(15, 15, 15, 0.7);
            color: #ffffff;
            border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        }
        
        QMenuBar::item:selected {
            background-color: rgba(255, 255, 255, 0.1);
            border-radius: 4px;
        }
        
        QMenu {
            background-color: rgba(20, 20, 20, 0.95);
            color: #ffffff;
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 8px;
            padding: 5px;
        }
        
        QMenu::item:selected {
            background-color: #0078d4;
            border-radius: 4px;
        }
        
        QPushButton {
            background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                                              stop:0 #0078d4, stop:1 #00aaff);
            color: white;
            border: none;
            border-radius: 10px;
            padding: 10px 24px;
            font-weight: 600;
            font-size: 13px;
        }
        
        QPushButton:hover {
            background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                                              stop:0 #106ebe, stop:1 #00c2ff);
        }
        
        QPushButton:pressed {
            background-color: #005a9e;
        }
        
        QLineEdit, QTextEdit {
            background-color: rgba(255, 255, 255, 0.05);
            color: white;
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 8px;
            padding: 12px;
            selection-background-color: #0078d4;
        }
        
        QLineEdit:focus {
            border: 1px solid #0078d4;
            background-color: rgba(255, 255, 255, 0.08);
        }
        
        QLabel {
            color: white;
        }
        
        QScrollBar:vertical {
            background-color: transparent;
            width: 8px;
            margin: 0px;
        }
        
        QScrollBar::handle:vertical {
            background-color: rgba(255, 255, 255, 0.2);
            border-radius: 4px;
            min-height: 30px;
        }
        
        QScrollBar::handle:vertical:hover {
            background-color: rgba(255, 255, 255, 0.3);
        }
        """
    
    @staticmethod
    def _get_default_light_stylesheet() -> str:
        """Default light theme stylesheet with Liquid Glass design"""
        return """
        QMainWindow, QWidget {
            background-color: #f5f7f8;
            color: black;
            font-family: 'Segoe UI', 'SF Pro Display', Roboto, sans-serif;
        }
        
        QFrame[class="glass-card"] {
            background-color: rgba(255, 255, 255, 0.7);
            border: 1px solid rgba(0, 0, 0, 0.05);
            border-radius: 15px;
        }
        
        QDialog {
            background-color: rgba(255, 255, 255, 0.95);
            border: 1px solid rgba(0, 0, 0, 0.1);
            border-radius: 12px;
        }
        
        QPushButton {
            background-color: #0078d4;
            color: white;
            border-radius: 10px;
            padding: 10px 24px;
            font-weight: 600;
        }
        
        QPushButton:hover {
            background-color: #106ebe;
        }
        
        QLineEdit {
            background-color: rgba(0, 0, 0, 0.03);
            border: 1px solid rgba(0, 0, 0, 0.08);
            border-radius: 8px;
            padding: 12px;
            color: black;
        }
        
        QLabel {
            color: black;
        }
        
        QScrollBar::handle:vertical {
            background-color: rgba(0, 0, 0, 0.1);
            border-radius: 4px;
        }
        """
