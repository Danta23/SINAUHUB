"""
Dashboard Module
Main dashboard content area - Redesigned with Widgetku System
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame,
                             QGridLayout, QScrollArea, QPushButton)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont, QPixmap, QColor
from src.auth import AuthManager
from src.utils import Database
from src.utils.visuals import FluidBackgroundWidget
from src.ui.widgets import (ClockWidget, WeatherWidget, StopwatchWidget, 
                             TodoWidget, StickyNoteWidget, TicTacToeWidget,
                             SpotifyWidget, NewsWidget, SudokuWidget,
                             MemoryMatchWidget, MathSprintWidget, WordScrambleWidget,
                             SnakeWidget, Widget2048, QuizWidget, FlappyBirdWidget,
                             SpaceInvadersWidget, HangmanWidget, WidgetSelectorDialog)
import config


class Dashboard(QWidget):
    """Dashboard main content area with Widgetku System"""
    
    ejajan_clicked = pyqtSignal()
    games_clicked = pyqtSignal()
    calculator_clicked = pyqtSignal()
    
    def __init__(self, parent=None, auth_manager: AuthManager = None):
        super().__init__(parent)
        self.auth_manager = auth_manager or AuthManager()
        self.widgets = {} # Track widget instances
        self.pinned_widgets = set()
        self.current_theme = "dark" # Default theme
        if self.auth_manager.current_user_id:
            db = Database()
            pinned = db.get_pinned_widgets(self.auth_manager.current_user_id)
            self.pinned_widgets = set(pinned)
        self.setup_ui()
    
    def setup_ui(self):
        """Setup Dashboard UI with Widgetku System"""
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        
        # 1. Premium Fluid Background
        self.bg = FluidBackgroundWidget(self, blob_count=8)
        self.layout.addWidget(self.bg)
        
        # 2. Outer container for content
        self.container = QVBoxLayout(self.bg)
        self.container.setContentsMargins(30, 20, 30, 0)
        self.container.setSpacing(25)
        
        # Scroll area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("background: transparent; border: none;")
        
        scroll_content = QWidget()
        scroll_content.setStyleSheet("background: transparent;")
        self.scroll_layout = QVBoxLayout(scroll_content)
        self.scroll_layout.setContentsMargins(0, 0, 10, 20)
        self.scroll_layout.setSpacing(30)
        
        # 1. Welcome Header
        header_row = QHBoxLayout()
        username = self.auth_manager.current_user.username if self.auth_manager.current_user else "User"
        self.welcome_label = QLabel(f"Selamat datang, {username}")
        self.welcome_label.setStyleSheet("font-size: 32px; font-weight: bold;")
        header_row.addWidget(self.welcome_label)
        header_row.addStretch()
        
        self.add_widget_btn = QPushButton("+ Tambah Widget")
        self.add_widget_btn.setFixedSize(160, 40)
        self.add_widget_btn.setCursor(Qt.PointingHandCursor)
        self.add_widget_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(0, 120, 212, 0.2);
                border: 1px solid #0078d4;
                color: #0078d4;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0078d4;
                color: white;
            }
        """)
        self.add_widget_btn.clicked.connect(self.show_widget_selector)
        header_row.addWidget(self.add_widget_btn)
        self.scroll_layout.addLayout(header_row)
        
        # 2. Hero Banner
        self.hero_banner = self._create_hero_banner()
        self.scroll_layout.addWidget(self.hero_banner)
        
        # 3. Widgetku Section
        self.widgetku_label = QLabel("Widgetku")
        self.widgetku_label.setStyleSheet("font-size: 20px; font-weight: bold;")
        self.scroll_layout.addWidget(self.widgetku_label)
        
        self.widget_grid_widget = QWidget()
        self.widget_grid = QGridLayout(self.widget_grid_widget)
        self.widget_grid.setContentsMargins(0, 0, 0, 0)
        self.widget_grid.setSpacing(20)
        self.scroll_layout.addWidget(self.widget_grid_widget)
        
        # Add default widgets
        self.add_widget("clock")
        self.add_widget("weather")
        self.add_widget("todo")
        
        self.scroll_layout.addStretch()
        
        scroll.setWidget(scroll_content)
        self.container.addWidget(scroll)
        
        # Create embedded widget selector panel
        from .widget_selector_panel import WidgetSelectorPanel
        self.widget_selector_panel = WidgetSelectorPanel(self)
        self.widget_selector_panel.widget_selected.connect(self.add_widget)
        self.widget_selector_panel.close_requested.connect(self.hide_widget_selector)

    def show_widget_selector(self):
        """Show embedded widget selection panel"""
        if hasattr(self.widget_selector_panel, 'update_theme'):
            self.widget_selector_panel.update_theme(self.current_theme)
        self.widget_selector_panel.show_at_center(self)
    
    def hide_widget_selector(self):
        """Hide widget selection panel"""
        self.widget_selector_panel.hide()

    def set_widget_pinned(self, widget_key, pinned):
        """Handle widget pinning/unpinning"""
        if pinned:
            self.pinned_widgets.add(widget_key)
        else:
            self.pinned_widgets.discard(widget_key)
        
        # Persistence
        if self.auth_manager.current_user_id:
            db = Database()
            db.set_widget_pinned(self.auth_manager.current_user_id, widget_key, pinned)
        
        self.update_grid()

    def update_grid(self):
        """Re-order widgets based on pinned status"""
        # Remove all widgets from layout first
        for i in reversed(range(self.widget_grid.count())): 
            item = self.widget_grid.itemAt(i)
            if item and item.widget():
                w = item.widget()
                self.widget_grid.removeWidget(w)
                w.setParent(None)
        
        # Sort keys: pinned first, then by addition order (dictionary order)
        sorted_keys = sorted(self.widgets.keys(), 
                            key=lambda k: (not (k in self.pinned_widgets), k))
        
        for i, key in enumerate(sorted_keys):
            widget = self.widgets[key]
            row, col = i // 4, i % 4
            self.widget_grid.addWidget(widget, row, col)
            widget.show()

    def add_widget(self, widget_key: str):
        """Add a specific widget to the grid"""
        widget = None
        if widget_key == "clock":
            widget = ClockWidget(auth_manager=self.auth_manager)
        elif widget_key == "weather":
            widget = WeatherWidget(auth_manager=self.auth_manager)
        elif widget_key == "stopwatch":
            widget = StopwatchWidget(auth_manager=self.auth_manager)
        elif widget_key == "todo":
            widget = TodoWidget(auth_manager=self.auth_manager)
        elif widget_key == "note":
            widget = StickyNoteWidget(auth_manager=self.auth_manager)
        elif widget_key == "tictactoe":
            widget = TicTacToeWidget(auth_manager=self.auth_manager)
        elif widget_key == "spotify":
            widget = SpotifyWidget(auth_manager=self.auth_manager)
        elif widget_key == "news":
            widget = NewsWidget(auth_manager=self.auth_manager)
        elif widget_key == "sudoku":
            widget = SudokuWidget(auth_manager=self.auth_manager)
        elif widget_key == "memory":
            widget = MemoryMatchWidget(auth_manager=self.auth_manager)
        elif widget_key == "math":
            widget = MathSprintWidget(auth_manager=self.auth_manager)
        elif widget_key == "scramble":
            widget = WordScrambleWidget(auth_manager=self.auth_manager)
        elif widget_key == "snake":
            widget = SnakeWidget(auth_manager=self.auth_manager)
        elif widget_key == "2048":
            widget = Widget2048(auth_manager=self.auth_manager)
        elif widget_key == "quiz":
            widget = QuizWidget(auth_manager=self.auth_manager)
        elif widget_key == "flappy":
            widget = FlappyBirdWidget(auth_manager=self.auth_manager)
        elif widget_key == "invaders":
            widget = SpaceInvadersWidget(auth_manager=self.auth_manager)
        elif widget_key == "hangman":
            widget = HangmanWidget(auth_manager=self.auth_manager)
            
        if widget:
            widget.widget_key = widget_key # Ensure key is set
            widget.is_pinned = (widget_key in self.pinned_widgets)
            # Update visual pin state
            if widget.is_pinned:
                widget.pin_btn.setStyleSheet("background: transparent; border: none; font-size: 14px; color: #ffcc00;")
            
            # Apply current theme to new widget
            if hasattr(widget, 'update_theme'):
                widget.update_theme(self.current_theme)
                
            widget.pinned_changed.connect(self.set_widget_pinned)
            self.widgets[widget_key] = widget
            self.update_grid()
            widget.close_btn.clicked.connect(lambda: self.remove_widget(widget))

    def remove_widget(self, widget):
        """Remove a widget and re-flow the grid"""
        self.widget_grid.removeWidget(widget)
        widget.deleteLater()
        # Note: In a full app, we would re-calculate all positions here

    def _create_hero_banner(self) -> QFrame:
        """Create the hero banner"""
        banner = QFrame()
        banner.setFixedHeight(200)
        banner.setObjectName("heroBanner")
        banner.setStyleSheet("""
            QFrame#heroBanner {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #106ebe, stop:1 #0078d4);
                border-radius: 20px;
            }
        """)
        
        layout = QVBoxLayout(banner)
        layout.setContentsMargins(40, 30, 40, 30)
        layout.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        
        self.hero_title = QLabel("Potensi SINAUHUB")
        self.hero_title.setStyleSheet("font-size: 24px; font-weight: bold; color: white;")
        layout.addWidget(self.hero_title)
        
        self.hero_desc = QLabel("Jelajahi berbagai modul pembelajaran dan alat produktivitas\nyang dirancang khusus untuk meningkatkan pengalaman belajarmu.")
        self.hero_desc.setStyleSheet("font-size: 14px; color: rgba(255, 255, 255, 0.9);")
        layout.addWidget(self.hero_desc)
        
        start_btn = QPushButton("Mulai Sekarang")
        start_btn.setFixedSize(140, 35)
        start_btn.setCursor(Qt.PointingHandCursor)
        start_btn.setStyleSheet("""
            QPushButton {
                background-color: white;
                color: #0078d4;
                border-radius: 6px;
                font-weight: bold;
                margin-top: 10px;
            }
            QPushButton:hover { background-color: #f0f0f0; }
        """)
        layout.addWidget(start_btn)
        
        return banner

    def update_theme(self, theme: str):
        """Update dashboard theme"""
        self.current_theme = theme
        if theme == "light":
            self.bg.bg_color = QColor(240, 240, 245)
            t_color = "black"
        else:
            self.bg.bg_color = QColor(10, 15, 30)
            t_color = "white"
            
        self.welcome_label.setStyleSheet(f"font-size: 32px; font-weight: bold; color: {t_color};")
        self.widgetku_label.setStyleSheet(f"font-size: 20px; font-weight: bold; color: {t_color};")
        
        # Hero banner usually stays distinctive, but let's ensure text is readable
        # If it's a blue background, white text is usually best. 
        # But for consistency with "all text", let's see. 
        # Actually, hero banner bg is hardcoded blue. White text is correct there.
        
        for widget in self.widgets.values():
            if hasattr(widget, 'update_theme'):
                widget.update_theme(theme)
