"""
Dashboard Widgets Module
Modular widgets for the SINAUHUB Dashboard
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QFrame, QPushButton, QLineEdit, QListWidget, 
                             QListWidgetItem, QTextEdit, QDialog, QScrollArea,
                             QGridLayout, QStackedLayout)
from PyQt5.QtCore import Qt, QTimer, QTime, QDate, pyqtSignal
from PyQt5.QtGui import QFont, QColor
from src.auth import AuthManager
from src.utils import Database

class BaseWidget(QFrame):
    """Base class for all dashboard widgets"""
    pinned_changed = pyqtSignal(str, bool) # key, pinned
    
    def __init__(self, title, icon, parent=None, auth_manager=None, widget_key=None):
        super().__init__(parent)
        self.widget_key = widget_key
        self.is_pinned = False
        self.auth_manager = auth_manager or AuthManager()
        self.db = Database()
        self.setFixedSize(220, 260)
        self.setObjectName("baseWidget")
        self.setStyleSheet("""
            QFrame#baseWidget {
                background-color: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 15px;
            }
            QFrame#baseWidget:hover {
                background-color: rgba(255, 255, 255, 0.08);
                border: 1px solid rgba(255, 255, 255, 0.2);
            }
        """)
        
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(15, 15, 15, 15)
        
        # Header
        header = QHBoxLayout()
        icon_label = QLabel(icon)
        icon_label.setStyleSheet("font-size: 16px; background: transparent;")
        header.addWidget(icon_label)
        
        title_label = QLabel(title)
        title_label.setStyleSheet("color: white; font-weight: bold; font-size: 12px;")
        header.addWidget(title_label)
        header.addStretch()
        
        self.pin_btn = QPushButton("📌")
        self.pin_btn.setFixedSize(24, 24)
        self.pin_btn.setCursor(Qt.PointingHandCursor)
        self.pin_btn.setStyleSheet("background: transparent; border: none; font-size: 14px; color: white;")
        self.pin_btn.clicked.connect(self.toggle_pin)
        header.addWidget(self.pin_btn)
        
        self.close_btn = QPushButton("×")
        self.close_btn.setFixedSize(20, 20)
        self.close_btn.setCursor(Qt.PointingHandCursor)
        self.close_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                color: white;
                font-size: 18px;
                border: none;
            }
            QPushButton:hover {
                color: #ff5252;
            }
        """)
        self.close_btn.clicked.connect(self.hide)
        header.addWidget(self.close_btn)
        self.layout.addLayout(header)
        
        # Content area
        self.content_widget = QWidget()
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setContentsMargins(0, 10, 0, 0)
        self.layout.addWidget(self.content_widget)

    def update_theme(self, theme):
        """Update widget theme"""
        if theme == "light":
            text_color = "black"
            bg_color = "rgba(0, 0, 0, 0.05)"
            border_color = "rgba(0, 0, 0, 0.1)"
            hover_bg = "rgba(0, 0, 0, 0.08)"
            hover_border = "rgba(0, 0, 0, 0.2)"
        else:
            text_color = "white"
            bg_color = "rgba(255, 255, 255, 0.05)"
            border_color = "rgba(255, 255, 255, 0.1)"
            hover_bg = "rgba(255, 255, 255, 0.08)"
            hover_border = "rgba(255, 255, 255, 0.2)"

        self.setStyleSheet(f"""
            QFrame#baseWidget {{
                background-color: {bg_color};
                border: 1px solid {border_color};
                border-radius: 15px;
            }}
            QFrame#baseWidget:hover {{
                background-color: {hover_bg};
                border: 1px solid {hover_border};
            }}
        """)
        
        # Update headers
        for i in range(self.layout.count()):
            item = self.layout.itemAt(i)
            if isinstance(item.layout(), QHBoxLayout):
                header = item.layout()
                for j in range(header.count()):
                    w = header.itemAt(j).widget()
                    if isinstance(w, QLabel):
                        if w.text() not in ["📌", "×"]: # Don't override icon labels unless needed
                            w.setStyleSheet(f"color: {text_color}; font-weight: bold; font-size: 12px;")
        
        # Custom logic for subclasses if needed
        self._update_child_widgets_theme(theme)

    def _update_child_widgets_theme(self, theme):
        """Override in subclasses to update specific content widgets"""
        pass

    def save_score_to_db(self, game_key, score):
        """Helper to save score if user is logged in"""
        if self.auth_manager and self.auth_manager.current_user_id:
            return self.db.save_score(self.auth_manager.current_user_id, game_key, score)
        return False

    def toggle_pin(self):
        self.is_pinned = not self.is_pinned
        if self.is_pinned:
            self.pin_btn.setStyleSheet("background: transparent; border: none; font-size: 14px; color: #ffcc00;")
        else:
            self.pin_btn.setStyleSheet("background: transparent; border: none; font-size: 14px; color: white;")
        self.pinned_changed.emit(self.widget_key or self.objectName(), self.is_pinned)

class ClockWidget(BaseWidget):
    """Digital Clock & Calendar Widget"""
    def __init__(self, parent=None, auth_manager=None):
        super().__init__("Jam & Kalender", "🕒", parent, auth_manager)
        
        self.time_label = QLabel()
        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setStyleSheet("color: #ffcc00; font-size: 36px; font-weight: bold;")
        self.content_layout.addWidget(self.time_label)
        
        self.date_label = QLabel()
        self.date_label.setAlignment(Qt.AlignCenter)
        self.date_label.setStyleSheet("color: white; font-size: 14px;")
        self.content_layout.addWidget(self.date_label)
        
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        self.update_time()
        
    def _update_child_widgets_theme(self, theme):
        if theme == "light":
            self.date_label.setStyleSheet("color: black; font-size: 14px;")
        else:
            self.date_label.setStyleSheet("color: white; font-size: 14px;")

    def update_time(self):
        curr_time = QTime.currentTime().toString("HH:mm")
        curr_date = QDate.currentDate().toString("dd MMM yyyy")
        self.time_label.setText(curr_time)
        self.date_label.setText(curr_date)

class WeatherWidget(BaseWidget):
    """Simulated Weather Widget"""
    def __init__(self, parent=None, auth_manager=None):
        super().__init__("Cuaca", "⛅", parent, auth_manager)
        
        icon = QLabel("☀️")
        icon.setAlignment(Qt.AlignCenter)
        icon.setStyleSheet("font-size: 48px; margin-top: 10px; background: transparent;")
        self.content_layout.addWidget(icon)
        
        self.temp_label = QLabel("32°C")
        self.temp_label.setAlignment(Qt.AlignCenter)
        self.temp_label.setStyleSheet("color: white; font-size: 28px; font-weight: bold;")
        self.content_layout.addWidget(self.temp_label)
        
        self.loc_label = QLabel("Surakarta, Indonesia")
        self.loc_label.setAlignment(Qt.AlignCenter)
        self.loc_label.setStyleSheet("color: white; font-size: 12px;")
        self.content_layout.addWidget(self.loc_label)

    def _update_child_widgets_theme(self, theme):
        if theme == "light":
            self.temp_label.setStyleSheet("color: black; font-size: 28px; font-weight: bold;")
            self.loc_label.setStyleSheet("color: black; font-size: 12px;")
        else:
            self.temp_label.setStyleSheet("color: white; font-size: 28px; font-weight: bold;")
            self.loc_label.setStyleSheet("color: white; font-size: 12px;")

class StopwatchWidget(BaseWidget):
    """Stopwatch Widget"""
    def __init__(self, parent=None, auth_manager=None):
        super().__init__("Stopwatch", "⏱️", parent, auth_manager)
        self.time = QTime(0, 0)
        
        self.display = QLabel("00:00:00")
        self.display.setAlignment(Qt.AlignCenter)
        self.display.setStyleSheet("color: #00d4ff; font-size: 32px; font-weight: bold; margin: 10px 0;")
        self.content_layout.addWidget(self.display)
        
        btn_layout = QHBoxLayout()
        self.start_btn = QPushButton("Mulai")
        self.reset_btn = QPushButton("Reset")
        
        for btn in [self.start_btn, self.reset_btn]:
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: rgba(255, 255, 255, 0.1);
                    color: white;
                    border-radius: 5px;
                    padding: 8px;
                    font-size: 11px;
                }
                QPushButton:hover { background-color: rgba(255, 255, 255, 0.2); }
            """)
            btn_layout.addWidget(btn)
        
        self.content_layout.addLayout(btn_layout)
        
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.start_btn.clicked.connect(self.toggle)
        self.reset_btn.clicked.connect(self.reset)
        
    def _update_child_widgets_theme(self, theme):
        if theme == "light":
            self.display.setStyleSheet("color: black; font-size: 32px; font-weight: bold; margin: 10px 0;")
            btn_style = "QPushButton { background-color: rgba(0, 0, 0, 0.05); color: black; border-radius: 5px; padding: 8px; font-size: 11px; } QPushButton:hover { background-color: rgba(0, 0, 0, 0.1); }"
        else:
            self.display.setStyleSheet("color: white; font-size: 32px; font-weight: bold; margin: 10px 0;")
            btn_style = "QPushButton { background-color: rgba(255, 255, 255, 0.1); color: white; border-radius: 5px; padding: 8px; font-size: 11px; } QPushButton:hover { background-color: rgba(255, 255, 255, 0.2); }"
        
        self.start_btn.setStyleSheet(btn_style)
        self.reset_btn.setStyleSheet(btn_style)

    def toggle(self):
        if self.timer.isActive():
            self.timer.stop()
            self.start_btn.setText("Mulai")
        else:
            self.timer.start(1000)
            self.start_btn.setText("Berhenti")
            
    def tick(self):
        self.time = self.time.addSecs(1)
        self.display.setText(self.time.toString("HH:mm:ss"))
        
    def reset(self):
        self.timer.stop()
        self.time = QTime(0, 0)
        self.display.setText("00:00:00")
        self.start_btn.setText("Mulai")

class TodoWidget(BaseWidget):
    """Quick Todo List Widget"""
    def __init__(self, parent=None, auth_manager=None):
        super().__init__("Todo List", "📝", parent, auth_manager)
        
        self.input = QLineEdit()
        self.input.setPlaceholderText("Tambah tugas...")
        self.input.setStyleSheet("""
            QLineEdit {
                background: rgba(0,0,0,0.2);
                border: 1px solid rgba(255,255,255,0.1);
                color: white;
                border-radius: 5px;
                padding: 5px;
            }
        """)
        self.input.returnPressed.connect(self.add_item)
        self.content_layout.addWidget(self.input)
        
        self.list = QListWidget()
        self.list.setStyleSheet("""
            QListWidget {
                background: transparent;
                border: none;
                color: rgba(255,255,255,0.8);
                font-size: 12px;
            }
            QListWidget::item { padding: 5px; border-bottom: 1px solid rgba(255,255,255,0.05); }
        """)
        self.content_layout.addWidget(self.list)
        
        # Add mock items
        for item in ["Belajar Python", "Tugas SinauHub", "Makan Siang"]:
            self.list.addItem(item)
            
    def _update_child_widgets_theme(self, theme):
        if theme == "light":
            self.input.setStyleSheet("QLineEdit { background: rgba(0,0,0,0.05); border: 1px solid rgba(0,0,0,0.1); color: black; border-radius: 5px; padding: 5px; }")
            self.list.setStyleSheet("QListWidget { background: transparent; border: none; color: black; font-size: 12px; } QListWidget::item { padding: 5px; border-bottom: 1px solid rgba(0,0,0,0.05); }")
        else:
            self.input.setStyleSheet("QLineEdit { background: rgba(0,0,0,0.2); border: 1px solid rgba(255,255,255,0.1); color: white; border-radius: 5px; padding: 5px; }")
            self.list.setStyleSheet("QListWidget { background: transparent; border: none; color: white; font-size: 12px; } QListWidget::item { padding: 5px; border-bottom: 1px solid rgba(255,255,255,0.05); }")

    def add_item(self):
        text = self.input.text().strip()
        if text:
            self.list.addItem(text)
            self.input.clear()

class StickyNoteWidget(BaseWidget):
    """Sticky Note Widget"""
    def __init__(self, parent=None, auth_manager=None):
        super().__init__("Catatan", "📌", parent, auth_manager)
        
        self.note = QTextEdit()
        self.note.setPlaceholderText("Tulis sesuatu...")
        self.note.setStyleSheet("""
            QTextEdit {
                background: rgba(255, 204, 0, 0.1);
                border: none;
                color: #ffcc00;
                font-family: 'Segoe UI';
                font-size: 13px;
                border-radius: 10px;
                padding: 10px;
            }
        """)
        self.content_layout.addWidget(self.note)

    def _update_child_widgets_theme(self, theme):
        if theme == "light":
            self.note.setStyleSheet("QTextEdit { background: rgba(255, 204, 0, 0.2); border: none; color: black; font-family: 'Segoe UI'; font-size: 13px; border-radius: 10px; padding: 10px; }")
        else:
            self.note.setStyleSheet("QTextEdit { background: rgba(255, 204, 0, 0.1); border: none; color: white; font-family: 'Segoe UI'; font-size: 13px; border-radius: 10px; padding: 10px; }")

class TicTacToeWidget(BaseWidget):
    """Playable Tic-Tac-Toe vs AI Widget"""
    def __init__(self, parent=None, auth_manager=None):
        super().__init__("Tic-Tac-Toe", "🎮", parent, auth_manager)
        self.board = [""] * 9
        self.current_theme = "dark"  # Initialize theme
        self.grid = QGridLayout()
        self.grid.setSpacing(5)
        self.buttons = []
        self.labels = []  # Labels to display X/O
        
        for i in range(9):
            # Create a container widget for button + label
            container = QWidget()
            container.setFixedSize(50, 50)
            container_layout = QStackedLayout(container)
            container_layout.setStackingMode(QStackedLayout.StackAll)
            container_layout.setContentsMargins(0, 0, 0, 0)
            
            # Button (background)
            btn = QPushButton("")
            btn.setFixedSize(50, 50)
            btn.clicked.connect(lambda checked, idx=i: self.make_move(idx))
            container_layout.addWidget(btn)
            self.buttons.append(btn)
            
            # Label (foreground text)
            label = QLabel("")
            label.setAlignment(Qt.AlignCenter)
            label.setFixedSize(50, 50)
            label.setAttribute(Qt.WA_TransparentForMouseEvents)  # Allow clicks to pass through
            label.setStyleSheet("background: transparent;")
            container_layout.addWidget(label)
            self.labels.append(label)
            
            self.grid.addWidget(container, i // 3, i % 3)
        
        # Apply initial button styles
        for i in range(9):
            self.update_button_style(i)
            
        self.content_layout.addLayout(self.grid)
        self.status = QLabel("Giliranmu (X)")
        self.status.setAlignment(Qt.AlignCenter)
        self.status.setStyleSheet("font-size: 11px; color: rgba(255,255,255,0.5);")
        self.content_layout.addWidget(self.status)
        
        # Restart button
        self.restart_btn = QPushButton("🔄 Main Lagi")
        self.restart_btn.setFixedHeight(30)
        self.restart_btn.setCursor(Qt.PointingHandCursor)
        self.restart_btn.clicked.connect(self.reset_game)
        self.restart_btn.setStyleSheet("""
            QPushButton {
                background: rgba(255, 255, 255, 0.1);
                border: 1px solid rgba(255, 255, 255, 0.2);
                border-radius: 5px;
                color: white;
                font-size: 11px;
            }
            QPushButton:hover {
                background: rgba(255, 255, 255, 0.15);
            }
        """)
        self.content_layout.addWidget(self.restart_btn)
    
    def reset_game(self):
        """Reset the game board"""
        self.board = [""] * 9
        for i in range(9):
            self.update_button_style(i)
        self.status.setText("Giliranmu (X)")

    def _update_child_widgets_theme(self, theme):
        self.current_theme = theme
        if theme == "light":
            self.status.setStyleSheet("font-size: 11px; color: black;")
            self.restart_btn.setStyleSheet("""
                QPushButton {
                    background: rgba(0, 0, 0, 0.05);
                    border: 1px solid rgba(0, 0, 0, 0.1);
                    border-radius: 5px;
                    color: black;
                    font-size: 11px;
                }
                QPushButton:hover {
                    background: rgba(0, 0, 0, 0.1);
                }
            """)
        else:
            self.status.setStyleSheet("font-size: 11px; color: white;")
            self.restart_btn.setStyleSheet("""
                QPushButton {
                    background: rgba(255, 255, 255, 0.1);
                    border: 1px solid rgba(255, 255, 255, 0.2);
                    border-radius: 5px;
                    color: white;
                    font-size: 11px;
                }
                QPushButton:hover {
                    background: rgba(255, 255, 255, 0.15);
                }
            """)
            
        for i in range(9):
            self.update_button_style(i)

    def update_button_style(self, idx):
        btn = self.buttons[idx]
        label = self.labels[idx]
        text = self.board[idx]
        theme = getattr(self, 'current_theme', 'dark')
        
        if theme == "light":
            btn_bg = "rgba(0, 0, 0, 0.08)"
            btn_border = "rgba(0, 0, 0, 0.2)"
        else:
            btn_bg = "rgba(255, 255, 255, 0.15)"
            btn_border = "rgba(255, 255, 255, 0.3)"
            
        # Determine text color
        if text == "X": 
            text_color = "#0099ff"  # Bright blue
        elif text == "O": 
            text_color = "#ff3333"  # Bright red
        else:
            text_color = "white" if theme == "dark" else "black"
        
        # Set label text and style
        label.setText(text)
        label.setStyleSheet(f"""
            background: transparent;
            color: {text_color};
            font-size: 24px;
            font-weight: bold;
        """)
        
        # Set button background
        hover_bg = "rgba(0,0,0,0.1)" if theme == "light" else "rgba(255,255,255,0.1)"
        
        btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {btn_bg};
                border: 1px solid {btn_border};
                border-radius: 5px;
            }}
            QPushButton:hover {{ 
                background-color: {hover_bg}; 
            }}
        """)

    def make_move(self, idx):
        if self.board[idx] or "Menang" in self.status.text(): return
        
        self.board[idx] = "X"
        self.update_button_style(idx)
        
        if self.check_win("X"):
            self.status.setText("Kamu Menang! 🎉")
            self.save_score_to_db("tictactoe", 50)
            return
        if "" not in self.board:
            self.status.setText("Seri! 🤝")
            return
            
        # AI Move (Random simple for now)
        self.status.setText("AI sedang berpikir...")
        QTimer.singleShot(500, self.ai_move)

    def ai_move(self):
        empty = [i for i, v in enumerate(self.board) if v == ""]
        if not empty: return
        import random
        idx = random.choice(empty)
        self.board[idx] = "O"
        self.update_button_style(idx)
        
        if self.check_win("O"):
            self.status.setText("AI Menang! 🤖")
        else:
            self.status.setText("Giliranmu (X)")

    def check_win(self, p):
        wins = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
        return any(all(self.board[i] == p for i in combo) for combo in wins)

class SpotifyWidget(BaseWidget):
    """Spotify-style Music Widget"""
    def __init__(self, parent=None, auth_manager=None):
        super().__init__("Spotify Highlights", "🎵", parent, auth_manager)
        
        self.album_art = QLabel()
        self.album_art.setFixedSize(120, 120)
        self.album_art.setAlignment(Qt.AlignCenter)
        self.album_art.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #1db954, stop:1 #191414);
            border-radius: 10px;
        """)
        self.album_art.setText("🎵")
        self.content_layout.addWidget(self.album_art, alignment=Qt.AlignCenter)
        
        self.song_label = QLabel("Lagu Populer Hari Ini")
        self.song_label.setStyleSheet("font-weight: bold; font-size: 14px; margin-top: 5px;")
        self.song_label.setAlignment(Qt.AlignCenter)
        self.content_layout.addWidget(self.song_label)
        
        self.artist_label = QLabel("Top Hits Indonesia")
        self.artist_label.setStyleSheet("color: rgba(255,255,255,0.5); font-size: 12px;")
        self.artist_label.setAlignment(Qt.AlignCenter)
        self.content_layout.addWidget(self.artist_label)
        
        self.controls_layout = QHBoxLayout()
        self.controls_layout.setSpacing(15)
        self.control_btns = []
        for icon in ["⏮️", "▶️", "⏭️"]:
            btn = QPushButton(icon)
            btn.setFixedSize(30, 30)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet("background: transparent; border: none; font-size: 18px; color: white;")
            self.controls_layout.addWidget(btn)
            self.control_btns.append(btn)
        self.content_layout.addLayout(self.controls_layout)

    def _update_child_widgets_theme(self, theme):
        if theme == "light":
            self.song_label.setStyleSheet("font-weight: bold; font-size: 14px; margin-top: 5px; color: black;")
            self.artist_label.setStyleSheet("color: black; font-size: 12px;")
            for btn in self.control_btns: btn.setStyleSheet("background: transparent; border: none; font-size: 18px; color: black;")
        else:
            self.song_label.setStyleSheet("font-weight: bold; font-size: 14px; margin-top: 5px; color: white;")
            self.artist_label.setStyleSheet("color: white; font-size: 12px;")
            for btn in self.control_btns: btn.setStyleSheet("background: transparent; border: none; font-size: 18px; color: white;")

class NewsWidget(BaseWidget):
    """News & School Info Widget"""
    def __init__(self, parent=None, auth_manager=None):
        super().__init__("Berita SINAUHUB", "📰", parent, auth_manager)
        
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.NoFrame)
        self.scroll.setStyleSheet("background: transparent;")
        
        self.news_container = QWidget()
        self.news_layout = QVBoxLayout(self.news_container)
        self.news_layout.setSpacing(10)
        
        self.news_items_data = [
            ("Lomba Coding Nasional", "Pendaftaran dibuka sampai 15 Feb."),
            ("Update V1.2.0 rilis!", "Nikmati fitur Widgetku sekarang."),
            ("Ujian Tengah Semester", "Jadwal resmi telah dirilis di mading."),
            ("Webinar AI 2026", "Join gratis via link di profile.")
        ]
        
        self.news_widgets = []
        self.setup_news_items()
            
        self.scroll.setWidget(self.news_container)
        self.content_layout.addWidget(self.scroll)

    def setup_news_items(self):
        # Clear old if any
        for w in self.news_widgets: w.deleteLater()
        self.news_widgets.clear()
        
        for title, desc in self.news_items_data:
            item = QFrame()
            item.setObjectName("newsItem")
            i_layout = QVBoxLayout(item)
            t = QLabel(title)
            t.setObjectName("newsTitle")
            d = QLabel(desc)
            d.setObjectName("newsDesc")
            d.setWordWrap(True)
            i_layout.addWidget(t)
            i_layout.addWidget(d)
            self.news_layout.addWidget(item)
            self.news_widgets.append(item)
            
    def _update_child_widgets_theme(self, theme):
        if theme == "light":
            item_bg = "rgba(0,0,0,0.05)"
            title_color = "black"
            desc_color = "black"
        else:
            item_bg = "rgba(255,255,255,0.05)"
            title_color = "white"
            desc_color = "white"
            
        for item in self.news_widgets:
            item.setStyleSheet(f"QFrame#newsItem {{ background: {item_bg}; border-radius: 8px; padding: 5px; }}")
            t = item.findChild(QLabel, "newsTitle")
            if t: t.setStyleSheet(f"font-weight: bold; font-size: 11px; color: {title_color};")
            d = item.findChild(QLabel, "newsDesc")
            if d: d.setStyleSheet(f"font-size: 10px; color: {desc_color};")

class SudokuWidget(BaseWidget):
    """Mini 4x4 Sudoku Game Widget"""
    def __init__(self, parent=None, auth_manager=None):
        super().__init__("Sudoku 4x4", "🧩", parent, auth_manager)
        self.grid = QGridLayout()
        self.grid.setSpacing(2)
        self.inputs = []
        
        # Simple 4x4 puzzle (0 = empty)
        self.solution = [
            1, 2, 3, 4,
            3, 4, 1, 2,
            2, 3, 4, 1,
            4, 1, 2, 3
        ]
        self.initial = [
            1, 0, 0, 4,
            0, 4, 1, 0,
            0, 3, 4, 0,
            4, 0, 0, 3
        ]
        
        for i in range(16):
            val = self.initial[i]
            edit = QLineEdit()
            edit.setFixedSize(35, 35)
            edit.setAlignment(Qt.AlignCenter)
            edit.setMaxLength(1)
            if val != 0:
                edit.setText(str(val))
                edit.setReadOnly(True)
                edit.setStyleSheet("background: rgba(255,255,255,0.1); color: #ffcc00; font-weight: bold; border: 1px solid rgba(255,255,255,0.2);")
            else:
                edit.setStyleSheet("background: rgba(0,0,0,0.2); color: white; border: 1px solid rgba(255,255,255,0.1);")
            self.grid.addWidget(edit, i // 4, i % 4)
            self.inputs.append(edit)
            
        self.content_layout.addLayout(self.grid)
        
        self.check_btn = QPushButton("Check")
        self.check_btn.setCursor(Qt.PointingHandCursor)
        self.check_btn.setStyleSheet("background: #0078d4; color: white; border-radius: 5px; padding: 5px; font-weight: bold;")
        self.check_btn.clicked.connect(self.check_solution)
        self.content_layout.addWidget(self.check_btn)
        
        self.status = QLabel("Isi kotak kosong!")
        self.status.setAlignment(Qt.AlignCenter)
        self.status.setStyleSheet("font-size: 10px; color: rgba(255,255,255,0.5);")
        self.content_layout.addWidget(self.status)

    def _update_child_widgets_theme(self, theme):
        if theme == "light":
            self.status.setStyleSheet("font-size: 10px; color: black;")
            bg_ro = "rgba(0,0,0,0.05)"
            bg_edit = "rgba(0,0,0,0.03)"
            color_ro = "black"
            color_edit = "black"
            border = "rgba(0,0,0,0.1)"
        else:
            self.status.setStyleSheet("font-size: 10px; color: rgba(255,255,255,0.5);")
            bg_ro = "rgba(255,255,255,0.1)"
            bg_edit = "rgba(0,0,0,0.2)"
            color_ro = "#ffcc00"
            color_edit = "white"
            border = "rgba(255,255,255,0.1)"
            
        for i, edit in enumerate(self.inputs):
            if self.initial[i] != 0:
                edit.setStyleSheet(f"background: {bg_ro}; color: {color_ro}; font-weight: bold; border: 1px solid {border};")
            else:
                edit.setStyleSheet(f"background: {bg_edit}; color: {color_edit}; border: 1px solid {border};")

    def check_solution(self):
        correct = True
        for i in range(16):
            text = self.inputs[i].text()
            if not text or int(text) != self.solution[i]:
                correct = False
                break
        if correct: 
            self.status.setText("Sempurna! ✨")
            self.save_score_to_db("sudoku", 100)
        else: self.status.setText("Masih ada yang salah ❌")

class MemoryMatchWidget(BaseWidget):
    """Simple Icon Memory Match Game"""
    def __init__(self, parent=None, auth_manager=None):
        super().__init__("Memory Match", "🧠", parent, auth_manager)
        self.icons = ["🍎", "🍌", "🍇", "🍓", "🍎", "🍌", "🍇", "🍓"]
        import random
        random.shuffle(self.icons)
        
        self.grid = QGridLayout()
        self.buttons = []
        self.first_guess = None
        self.matches = 0
        
        for i in range(8):
            btn = QPushButton("?")
            btn.setFixedSize(45, 60)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet("background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.1); font-size: 20px; border-radius: 8px;")
            btn.clicked.connect(lambda checked, idx=i: self.flip(idx))
            self.grid.addWidget(btn, i // 4, i % 4)
            self.buttons.append(btn)
            
        self.content_layout.addLayout(self.grid)
        self.status = QLabel("Cari pasangan ikon!")
        self.status.setAlignment(Qt.AlignCenter)
        self.status.setStyleSheet("font-size: 10px; color: rgba(255,255,255,0.5);")
        self.content_layout.addWidget(self.status)

    def _update_child_widgets_theme(self, theme):
        if theme == "light":
            self.status.setStyleSheet("font-size: 10px; color: black;")
            btn_bg = "rgba(0,0,0,0.05)"
            btn_color = "black"
            btn_border = "rgba(0,0,0,0.1)"
        else:
            self.status.setStyleSheet("font-size: 10px; color: white;")
            btn_bg = "rgba(255,255,255,0.05)"
            btn_color = "white" # Or relevant icon color
            btn_border = "rgba(255,255,255,0.1)"
            
        for btn in self.buttons:
            # Note: icons are inherently colored, so we mostly care about background/border
            btn.setStyleSheet(f"background: {btn_bg}; border: 1px solid {btn_border}; font-size: 20px; border-radius: 8px; color: {btn_color};")

    def flip(self, idx):
        if self.buttons[idx].text() != "?" or self.status.text() == "Menang!": return
        
        self.buttons[idx].setText(self.icons[idx])
        if self.first_guess is None:
            self.first_guess = idx
        else:
            if self.icons[self.first_guess] == self.icons[idx]:
                self.matches += 1
                self.first_guess = None
                if self.matches == 4: 
                    self.status.setText("Menang! ✨")
                    self.save_score_to_db("memory", 50)
            else:
                # Capture values by default arguments to avoid NoneType error after resetting first_guess
                i1, i2 = self.first_guess, idx
                QTimer.singleShot(500, lambda: self.reset_flips(i1, i2))
                self.first_guess = None

    def reset_flips(self, i1, i2):
        self.buttons[i1].setText("?")
        self.buttons[i2].setText("?")

class MathSprintWidget(BaseWidget):
    """Fast-paced Math Challenge"""
    def __init__(self, parent=None, auth_manager=None):
        super().__init__("Math Sprint", "➗", parent, auth_manager)
        self.score = 0
        self.ans = 0
        
        self.q_label = QLabel("Siap?")
        self.q_label.setAlignment(Qt.AlignCenter)
        self.q_label.setStyleSheet("font-size: 24px; font-weight: bold; color: #00ff88; margin: 10px 0;")
        self.content_layout.addWidget(self.q_label)
        
        self.ans_input = QLineEdit()
        self.ans_input.setPlaceholderText("Jawaban...")
        self.ans_input.setAlignment(Qt.AlignCenter)
        self.ans_input.setStyleSheet("background: rgba(0,0,0,0.3); color: white; border-radius: 5px; padding: 5px;")
        self.ans_input.returnPressed.connect(self.check_ans)
        self.content_layout.addWidget(self.ans_input)
        
        self.score_label = QLabel("Skor: 0")
        self.score_label.setAlignment(Qt.AlignCenter)
        self.score_label.setStyleSheet("color: rgba(255,255,255,0.5);")
        self.content_layout.addWidget(self.score_label)
        
        self.next_q()

    def _update_child_widgets_theme(self, theme):
        if theme == "light":
            self.score_label.setStyleSheet("color: black;")
            self.q_label.setStyleSheet("font-size: 24px; font-weight: bold; color: #009900; margin: 10px 0;")
            self.ans_input.setStyleSheet("background: rgba(0,0,0,0.05); color: black; border-radius: 5px; padding: 5px; border: 1px solid rgba(0,0,0,0.1);")
        else:
            self.score_label.setStyleSheet("color: white;")
            self.q_label.setStyleSheet("font-size: 24px; font-weight: bold; color: #00ff88; margin: 10px 0;")
            self.ans_input.setStyleSheet("background: rgba(0,0,0,0.3); color: white; border-radius: 5px; padding: 5px; border: 1px solid rgba(255,255,255,0.1);")

    def next_q(self):
        import random
        a, b = random.randint(1, 10), random.randint(1, 10)
        self.ans = a + b
        self.q_label.setText(f"{a} + {b} = ?")
        self.ans_input.clear()
        self.ans_input.setFocus()

    def check_ans(self):
        try:
            if int(self.ans_input.text()) == self.ans:
                self.score += 1
                self.save_score_to_db("math", 1)
                self.score_label.setText(f"Skor: {self.score}")
                self.next_q()
            else:
                self.q_label.setText("Salah!")
                QTimer.singleShot(1000, self.next_q)
        except: pass

class WordScrambleWidget(BaseWidget):
    """School Word Unscramble"""
    def __init__(self, parent=None, auth_manager=None):
        super().__init__("Scramble", "🔠", parent, auth_manager)
        self.words = ["SINAUHUB", "BELAJAR", "SEKOLAH", "PINTAR", "GURU", "MURID"]
        self.current_word = ""
        self.scrambled = ""
        
        self.disp = QLabel("")
        self.disp.setAlignment(Qt.AlignCenter)
        self.disp.setStyleSheet("font-size: 22px; font-weight: bold; color: #ff00ff; margin-bottom: 10px;")
        self.content_layout.addWidget(self.disp)
        
        self.scramble_input = QLineEdit()
        self.scramble_input.setPlaceholderText("Tebak kata...")
        self.scramble_input.setAlignment(Qt.AlignCenter)
        self.scramble_input.setStyleSheet("background: rgba(255,255,255,0.05); color: white; border-radius: 5px; padding: 5px;")
        self.scramble_input.returnPressed.connect(self.check_word)
        self.content_layout.addWidget(self.scramble_input)
        
        self.next_word()

    def _update_child_widgets_theme(self, theme):
        if theme == "light":
            self.disp.setStyleSheet("font-size: 22px; font-weight: bold; color: black; margin-bottom: 10px;")
            self.scramble_input.setStyleSheet("background: rgba(0,0,0,0.05); color: black; border-radius: 5px; padding: 5px; border: 1px solid rgba(0,0,0,0.1);")
        else:
            self.disp.setStyleSheet("font-size: 22px; font-weight: bold; color: white; margin-bottom: 10px;")
            self.scramble_input.setStyleSheet("background: rgba(255,255,255,0.05); color: white; border-radius: 5px; padding: 5px; border: 1px solid rgba(255,255,255,0.1);")

    def next_word(self):
        import random
        self.current_word = random.choice(self.words)
        s = list(self.current_word)
        random.shuffle(s)
        self.scrambled = "".join(s)
        self.disp.setText(self.scrambled)
        self.disp.setText(self.scrambled)
        self.scramble_input.clear()

    def check_word(self):
        if self.scramble_input.text().upper() == self.current_word:
            self.disp.setText("BENAR! 🎉")
            self.save_score_to_db("scramble", 20)
            QTimer.singleShot(1000, self.next_word)
        else:
            self.scramble_input.setStyleSheet(self.scramble_input.styleSheet() + "border: 1px solid red;")
            QTimer.singleShot(500, lambda: self.scramble_input.setStyleSheet(self.scramble_input.styleSheet().replace("border: 1px solid red;", "")))

class SnakeWidget(BaseWidget):
    """Classic Snake Game Widget"""
    def update_canvas(self):
        # Clear old styles or just update all if small grid
        for i in range(self.grid_size * self.grid_size):
            r, c = i // self.grid_size, i % self.grid_size
            cell = self.canvas_grid.itemAt(i).widget()
            if (r, c) == self.snake[0]:
                cell.setStyleSheet("background: #00ff88; border-radius: 2px;") # Head
            elif (r, c) in self.snake:
                cell.setStyleSheet("background: #008844; border-radius: 2px;") # Body
            elif (r, c) == self.food:
                cell.setStyleSheet("background: #ff5252; border-radius: 5px;") # Food
            else:
                cell.setStyleSheet("background: #000;")

    def __init__(self, parent=None, auth_manager=None):
        super().__init__("Snake Game", "🐍", parent, auth_manager)
        self.snake = [(5, 5), (5, 6), (5, 7)]
        self.direction = (0, -1)
        self.food = (2, 2)
        self.grid_size = 12
        
        self.canvas = QFrame()
        self.canvas.setFixedSize(180, 180)
        self.canvas.setStyleSheet("background: #000; border: 1px solid #333;")
        self.canvas_grid = QGridLayout(self.canvas)
        self.canvas_grid.setSpacing(1)
        self.canvas_grid.setContentsMargins(1,1,1,1)
        
        for i in range(self.grid_size * self.grid_size):
            cell = QFrame()
            cell.setFixedSize(13, 13)
            cell.setStyleSheet("background: #000;")
            self.canvas_grid.addWidget(cell, i // self.grid_size, i % self.grid_size)
            
        self.content_layout.addWidget(self.canvas, alignment=Qt.AlignCenter)
        
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.game_loop)
        
        self.start_btn = QPushButton("Mulai Main")
        self.start_btn.setCursor(Qt.PointingHandCursor)
        self.start_btn.clicked.connect(self.start_game)
        self.content_layout.addWidget(self.start_btn)
        
        ctrls = QGridLayout()
        up = QPushButton("▲")
        left = QPushButton("◀")
        right = QPushButton("▶")
        down = QPushButton("▼")
        self.snake_ctrl_btns = [up, left, right, down]
        
        for b in self.snake_ctrl_btns: 
            b.setFixedSize(30,30)
            b.setStyleSheet("background: rgba(255,255,255,0.1); border-radius: 5px; color: white;")
            
        up.clicked.connect(lambda: self.set_dir(0, -1))
        left.clicked.connect(lambda: self.set_dir(-1, 0))
        right.clicked.connect(lambda: self.set_dir(1, 0))
        down.clicked.connect(lambda: self.set_dir(0, 1))
        
        ctrls.addWidget(up, 0, 1)
        ctrls.addWidget(left, 1, 0)
        ctrls.addWidget(right, 1, 2)
        ctrls.addWidget(down, 1, 1)
        self.content_layout.addLayout(ctrls)
        
    def _update_child_widgets_theme(self, theme):
        if theme == "light":
            self.start_btn.setStyleSheet("color: black;")
            btn_style = "background: rgba(0,0,0,0.05); border-radius: 5px; color: black;"
        else:
            self.start_btn.setStyleSheet("color: white;")
            btn_style = "background: rgba(255,255,255,0.1); border-radius: 5px; color: white;"
            
        for b in self.snake_ctrl_btns:
            b.setStyleSheet(btn_style)
        
        self.update_canvas()

    def start_game(self):
        self.snake = [(5, 5), (5, 6), (5, 7)]
        self.direction = (0, -1)
        self.timer.start(200)
        self.start_btn.hide()

    def set_dir(self, x, y):
        if (x*-1, y*-1) != self.direction: self.direction = (x, y)

    def game_loop(self):
        head_x, head_y = self.snake[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])
        
        if (new_head[0] < 0 or new_head[0] >= self.grid_size or 
            new_head[1] < 0 or new_head[1] >= self.grid_size or 
            new_head in self.snake):
            self.timer.stop()
            self.start_btn.show()
            self.start_btn.setText("Game Over! Ulang?")
            # Snake score = length - 3
            self.save_score_to_db("snake", (len(self.snake) - 3) * 10)
            return
            
        self.snake.insert(0, new_head)
        if new_head == self.food:
            import random
            self.food = (random.randint(0, self.grid_size-1), random.randint(0, self.grid_size-1))
        else:
            self.snake.pop()
        self.update_canvas()

class Widget2048(BaseWidget):
    """2048 Puzzle Game Widget"""
    def __init__(self, parent=None, auth_manager=None):
        super().__init__("2048", "🔢", parent, auth_manager)
        self.board = [[0]*4 for _ in range(4)]
        self.grid = QGridLayout()
        self.grid.setSpacing(5)
        self.labels = []
        
        for r in range(4):
            row_labels = []
            for c in range(4):
                lbl = QLabel("")
                lbl.setFixedSize(40, 40)
                lbl.setAlignment(Qt.AlignCenter)
                lbl.setStyleSheet("background: rgba(255,255,255,0.05); border-radius: 5px; font-weight: bold;")
                self.grid.addWidget(lbl, r, c)
                row_labels.append(lbl)
            self.labels.append(row_labels)
            
        self.content_layout.addLayout(self.grid)
        self.add_tile()
        self.add_tile()
        self.update_board()
        
        # Simple controls
        self.btns_layout = QHBoxLayout()
        self.control_btns = []
        for d in ["L", "U", "D", "R"]:
            b = QPushButton(d)
            b.setFixedSize(30, 30)
            b.clicked.connect(lambda checked, move=d: self.make_move(move))
            self.btns_layout.addWidget(b)
            self.control_btns.append(b)
        self.content_layout.addLayout(self.btns_layout)

    def _update_child_widgets_theme(self, theme):
        self.current_theme = theme
        if theme == "light":
            btn_style = "QPushButton { background: rgba(0,0,0,0.05); color: black; border-radius: 5px; } QPushButton:hover { background: rgba(0,0,0,0.1); }"
        else:
            btn_style = "QPushButton { background: rgba(255,255,255,0.1); color: white; border-radius: 5px; } QPushButton:hover { background: rgba(255,255,255,0.2); }"
        
        for b in self.control_btns: b.setStyleSheet(btn_style)
        self.update_board() # Refresh tile colors

    def add_tile(self):
        import random
        empty = [(r, c) for r in range(4) for c in range(4) if self.board[r][c] == 0]
        if empty:
            r, c = random.choice(empty)
            self.board[r][c] = 2

    def update_board(self):
        # Determine theme for empty tiles
        # We can't easily access parent theme here unless stored, but we can infer or pass it.
        # Actually Widget2048 doesn't store theme state. 
        # But update_theme calls update_board. We should store current_theme.
        is_light = getattr(self, 'current_theme', 'dark') == "light"
        
        colors = {0: "rgba(0,0,0,0.05)" if is_light else "rgba(255,255,255,0.05)", 
                  2: "#eee4da", 4: "#ede0c8", 8: "#f2b179", 16: "#f59563"}
                  
        for r in range(4):
            for c in range(4):
                val = self.board[r][c]
                self.labels[r][c].setText(str(val) if val else "")
                color = colors.get(val, "#edc22e")
                text_color = 'black' if val < 8 else 'white'
                if val == 0: text_color = 'black' if is_light else 'white'
                
                self.labels[r][c].setStyleSheet(f"background: {color}; color: {text_color}; border-radius: 5px; font-weight: bold;")

    def make_move(self, move):
        import random
        # Simplified move simulation: shift tiles and add new one
        if move == "U": self.board = [row[1:] + [row[0]] for row in self.board]
        elif move == "D": self.board = [[row[-1]] + row[:-1] for row in self.board]
        elif move == "L": self.board = self.board[1:] + [self.board[0]]
        elif move == "R": self.board = [self.board[-1]] + self.board[:-1]
        
        self.add_tile()
        self.update_board()
        # Save cumulative score (sum of all tiles)
        total_score = sum(sum(row) for row in self.board)
        self.save_score_to_db("2048", total_score)

class QuizWidget(BaseWidget):
    """General Knowledge Quiz Widget"""
    def __init__(self, parent=None, auth_manager=None):
        super().__init__("Quiz Pintar", "❓", parent, auth_manager)
        self.questions = [
            ("Ibu kota Indonesia?", ["Jakarta", "Bandung", "Surabaya"], 0),
            ("2 + 2 * 2 = ?", ["4", "6", "8"], 1),
            ("Planet terbesar?", ["Mars", "Jupiter", "Saturnus"], 1)
        ]
        self.cur = 0
        
        self.q_label = QLabel("")
        self.q_label.setWordWrap(True)
        self.q_label.setStyleSheet("font-weight: bold; font-size: 13px; margin-bottom: 10px; color: white;")
        self.content_layout.addWidget(self.q_label)
        
        self.quiz_btns = []
        for i in range(3):
            btn = QPushButton("")
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet("background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.1); border-radius: 5px; padding: 5px; text-align: left; color: white;")
            btn.clicked.connect(lambda checked, idx=i: self.check(idx))
            self.content_layout.addWidget(btn)
            self.quiz_btns.append(btn)
            
        self.next_q()

    def _update_child_widgets_theme(self, theme):
        if theme == "light":
            self.q_label.setStyleSheet("font-weight: bold; font-size: 13px; margin-bottom: 10px; color: black;")
            btn_style = "QPushButton { background: rgba(0,0,0,0.05); border: 1px solid rgba(0,0,0,0.1); border-radius: 5px; padding: 5px; text-align: left; color: black; }"
        else:
            self.q_label.setStyleSheet("font-weight: bold; font-size: 13px; margin-bottom: 10px; color: white;")
            btn_style = "QPushButton { background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.1); border-radius: 5px; padding: 5px; text-align: left; color: white; }"
        
        if hasattr(self, 'quiz_btns'):
            for b in self.quiz_btns: b.setStyleSheet(btn_style)

    def next_q(self):
        # Safety check
        if not hasattr(self, 'quiz_btns') or not self.quiz_btns: return

        if self.cur >= len(self.questions):
            self.q_label.setText("Selesai! 🎉")
            for b in self.quiz_btns: b.hide()
            self.save_score_to_db("quiz", self.cur * 10)
            return
            
        q, opts, self.ans = self.questions[self.cur]
        self.q_label.setText(q)
        for i, opt in enumerate(opts):
            if i < len(self.quiz_btns):
                self.quiz_btns[i].setText(opt)

    def check(self, idx):
        if idx == self.ans:
            self.cur += 1
            self.next_q()
        else:
            self.quiz_btns[idx].setStyleSheet(self.quiz_btns[idx].styleSheet() + "border: 1px solid red;")

class FlappyBirdWidget(BaseWidget):
    """Mini Flappy Bird Game Widget"""
    def __init__(self, parent=None, auth_manager=None):
        super().__init__("Flappy Bird", "🐦", parent, auth_manager)
        self.bird_y = 100
        self.vel = 0
        self.pipes = [(200, 100)] # x, gap_y
        
        self.canvas = QFrame()
        self.canvas.setFixedSize(180, 180)
        self.canvas.setStyleSheet("background: #4ec0ca; border: 1px solid #333;")
        
        self.bird = QFrame(self.canvas)
        self.bird.setFixedSize(20, 20)
        self.bird.setStyleSheet("background: #f1c40f; border-radius: 10px; border: 1px solid #d4ac0d;")
        self.bird.move(40, self.bird_y)
        
        self.pipe = QFrame(self.canvas)
        self.pipe.setFixedSize(30, 180)
        self.pipe.setStyleSheet("background: #2ecc71; border: 2px solid #27ae60;")
        self.pipe_x = 180
        self.pipe_gap_y = 60
        self.pipe.move(self.pipe_x, 0) # Just one for now
        
        self.content_layout.addWidget(self.canvas, alignment=Qt.AlignCenter)
        
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.game_loop)
        
        self.start_btn = QPushButton("Lompat!")
        self.start_btn.setFixedSize(180, 40)
        self.start_btn.clicked.connect(self.jump)
        self.content_layout.addWidget(self.start_btn)
        
        self.msg = QLabel("Klik untuk Mulai")
        self.msg.setAlignment(Qt.AlignCenter)
        self.msg.setStyleSheet("color: white;")
        self.content_layout.addWidget(self.msg)

    def _update_child_widgets_theme(self, theme):
        if theme == "light":
            self.msg.setStyleSheet("color: black;")
            self.start_btn.setStyleSheet("color: black; background: #e0e0e0; border-radius: 5px;")
        else:
            self.msg.setStyleSheet("color: white;")
            self.start_btn.setStyleSheet("color: white; background: #333; border-radius: 5px;")

    def jump(self):
        if not self.timer.isActive():
            self.timer.start(50)
            self.msg.hide()
        self.vel = -10

    def game_loop(self):
        self.vel += 1
        self.bird_y += self.vel
        self.pipe_x -= 5
        if self.pipe_x < -30:
            import random
            self.pipe_x = 180
            self.pipe_gap_y = random.randint(20, 100)
            
        # Collision
        if self.bird_y < 0 or self.bird_y > 170:
            self.game_over()
        if self.pipe_x < 60 and self.pipe_x > 10:
             if self.bird_y < self.pipe_gap_y or self.bird_y > self.pipe_gap_y + 40:
                 # simplified gap check
                 pass # collision detection would go here
                 
        self.update_view()

    def game_over(self):
        self.timer.stop()
        self.bird_y = 100
        self.pipe_x = 180
        self.msg.show()
        score = int(abs(180 - self.pipe_x) / 10) # Simple proxy for score
        self.msg.setText(f"Kalah! Skor: {score}")
        self.save_score_to_db("flappy", score)

    def update_view(self):
        self.bird.move(40, self.bird_y)
        self.pipe.move(self.pipe_x, 0)
        # Visual gap is hard with one QFrame, but good enough for mini

class SpaceInvadersWidget(BaseWidget):
    """Mini Space Invaders Game Widget"""
    def __init__(self, parent=None, auth_manager=None):
        super().__init__("Space Invaders", "🛸", parent, auth_manager)
        self.player_x = 90
        self.aliens = [(i*40, 30) for i in range(4)]
        
        self.canvas = QFrame()
        self.canvas.setFixedSize(180, 150)
        self.canvas.setStyleSheet("background: #000; border: 1px solid #333;")
        
        self.cannon = QFrame(self.canvas)
        self.cannon.setFixedSize(20, 10)
        self.cannon.setStyleSheet("background: #00ff00; border-radius: 2px;")
        self.cannon.move(self.player_x, 130)
        
        # Aliens
        self.alien_frames = []
        for x, y in self.aliens:
            a = QLabel("👾", self.canvas)
            a.setFixedSize(20, 20)
            a.move(x, y)
            self.alien_frames.append(a)
            
        self.content_layout.addWidget(self.canvas, alignment=Qt.AlignCenter)
        
        ctrls = QHBoxLayout()
        l_btn = QPushButton("◀")
        r_btn = QPushButton("▶")
        f_btn = QPushButton("🔥")
        self.invader_ctrl_btns = [l_btn, r_btn, f_btn]
        
        for b in self.invader_ctrl_btns: b.setFixedSize(40, 40)
        l_btn.clicked.connect(lambda: self.move(-10))
        r_btn.clicked.connect(lambda: self.move(10))
        ctrls.addWidget(l_btn)
        ctrls.addWidget(f_btn)
        ctrls.addWidget(r_btn)
        self.content_layout.addLayout(ctrls)

    def _update_child_widgets_theme(self, theme):
        if theme == "light":
            btn_style = "QPushButton { background: rgba(0,0,0,0.05); color: black; border-radius: 5px; } QPushButton:hover { background: rgba(0,0,0,0.1); }"
        else:
            btn_style = "QPushButton { background: rgba(255,255,255,0.1); color: white; border-radius: 5px; } QPushButton:hover { background: rgba(255,255,255,0.2); }"
            
        for b in self.invader_ctrl_btns:
            b.setStyleSheet(btn_style)

    def move(self, dx):
        self.player_x = max(0, min(160, self.player_x + dx))
        self.cannon.move(self.player_x, 130)

class HangmanWidget(BaseWidget):
    """Mini Hangman Game Widget"""
    def __init__(self, parent=None, auth_manager=None):
        super().__init__("Hangman", "😵", parent, auth_manager)
        self.words = ["PYTHON", "SINAU", "KREATIF", "CERDAS"]
        self.word = ""
        self.guessed = []
        self.mistakes = 0
        
        self.disp = QLabel("")
        self.disp.setAlignment(Qt.AlignCenter)
        self.disp.setStyleSheet("font-size: 20px; font-weight: bold; letter-spacing: 5px; color: #ff5252;")
        self.content_layout.addWidget(self.disp)
        
        self.input = QLineEdit()
        self.input.setPlaceholderText("Huruf...")
        self.input.setMaxLength(1)
        self.input.setAlignment(Qt.AlignCenter)
        self.input.returnPressed.connect(self.guess)
        self.content_layout.addWidget(self.input)
        
        self.info = QLabel("Kesalahan: 0/6")
        self.info.setAlignment(Qt.AlignCenter)
        self.info.setStyleSheet("color: white;")
        self.content_layout.addWidget(self.info)
        
        self.next_round()

    def _update_child_widgets_theme(self, theme):
        if theme == "light":
            self.disp.setStyleSheet("font-size: 20px; font-weight: bold; letter-spacing: 5px; color: #d32f2f;")
            self.info.setStyleSheet("color: black;")
            self.input.setStyleSheet("background: rgba(0,0,0,0.05); color: black; border-radius: 5px; padding: 5px; border: 1px solid rgba(0,0,0,0.1);")
        else:
            self.disp.setStyleSheet("font-size: 20px; font-weight: bold; letter-spacing: 5px; color: #ff5252;")
            self.info.setStyleSheet("color: white;")
            self.input.setStyleSheet("background: rgba(255,255,255,0.05); color: white; border-radius: 5px; padding: 5px; border: 1px solid rgba(255,255,255,0.1);")

    def next_round(self):
        import random
        self.word = random.choice(self.words)
        self.guessed = []
        self.mistakes = 0
        self.update_disp()

    def update_disp(self):
        d = " ".join([c if c in self.guessed else "_" for c in self.word])
        self.disp.setText(d)
        self.info.setText(f"Kesalahan: {self.mistakes}/6")

    def guess(self):
        char = self.input.text().upper()
        self.input.clear()
        if not char or char in self.guessed: return
        
        self.guessed.append(char)
        if char not in self.word:
            self.mistakes += 1
            if self.mistakes >= 6:
                self.disp.setText(self.word)
                QTimer.singleShot(2000, self.next_round)
                return
        
        if all(c in self.guessed for c in self.word):
            self.disp.setText("MENANG! ✨")
            self.save_score_to_db("hangman", 50)
            QTimer.singleShot(2000, self.next_round)
        else:
            self.update_disp()

class WidgetSelectorDialog(QDialog):
    """Dialog to choose and add new widgets"""
    widget_selected = pyqtSignal(str)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Tambah Widget")
        self.setFixedSize(400, 500)
        self.setStyleSheet("background-color: #1a1f33; color: white;")
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        
        self.title = QLabel("Pilih Widget")
        self.title.setStyleSheet("font-size: 24px; font-weight: bold; margin-bottom: 20px; color: white;")
        layout.addWidget(self.title)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("background: transparent;")
        
        container = QWidget()
        container.setStyleSheet("background: transparent;")
        c_layout = QVBoxLayout(container)
        c_layout.setSpacing(10)
        
        widgets = [
            ("🕒 Jam & Kalender", "clock"),
            ("⛅ Cuaca", "weather"),
            ("⏱️ Stopwatch", "stopwatch"),
            ("📝 Todo List", "todo"),
            ("📌 Catatan Tempel", "note"),
            ("🎮 Mini Game (Tic-Tac-Toe)", "tictactoe"),
            ("🎵 Music Popular Highlights", "spotify"),
            ("📰 Berita & Info Sekolah", "news"),
            ("🧩 Sudoku 4x4", "sudoku"),
            ("🧠 Memory Match", "memory"),
            ("➗ Math Sprint", "math"),
            ("🔠 Word Scramble", "scramble"),
            ("🐍 Snake Game", "snake"),
            ("🔢 2048 Puzzle", "2048"),
            ("❓ Quiz Pintar", "quiz"),
            ("🐦 Flappy Bird", "flappy"),
            ("🛸 Space Invaders", "invaders"),
            ("😵 Hangman Challenge", "hangman")
        ]
        
        self.selector_btns = []
        for name, key in widgets:
            btn = QPushButton(name)
            btn.setFixedHeight(50)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: rgba(255, 255, 255, 0.05);
                    border: 1px solid rgba(255, 255, 255, 0.1);
                    border-radius: 10px;
                    text-align: left;
                    padding-left: 20px;
                    font-size: 14px;
                    color: white;
                }
                QPushButton:hover {
                    background-color: rgba(255, 255, 255, 0.1);
                    border: 1px solid #0078d4;
                }
            """)
            btn.clicked.connect(lambda checked, k=key: self.select(k))
            c_layout.addWidget(btn)
            self.selector_btns.append(btn)

        
        scroll.setWidget(container)
        layout.addWidget(scroll)

    def update_theme(self, theme):
        if theme == "light":
            self.setStyleSheet("background-color: #f0f0f5; color: black;")
            if hasattr(self, 'title'):
                self.title.setStyleSheet("font-size: 24px; font-weight: bold; margin-bottom: 20px; color: black;")
            btn_style = """
                QPushButton {
                    background-color: rgba(0, 0, 0, 0.05);
                    border: 1px solid rgba(0, 0, 0, 0.1);
                    border-radius: 10px;
                    text-align: left;
                    padding-left: 20px;
                    font-size: 14px;
                    color: black;
                }
                QPushButton:hover {
                    background-color: rgba(0, 0, 0, 0.1);
                    border: 1px solid #0078d4;
                }
            """
        else:
            self.setStyleSheet("background-color: #1a1f33; color: white;")
            if hasattr(self, 'title'):
                self.title.setStyleSheet("font-size: 24px; font-weight: bold; margin-bottom: 20px; color: white;")
            btn_style = """
                QPushButton {
                    background-color: rgba(255, 255, 255, 0.05);
                    border: 1px solid rgba(255, 255, 255, 0.1);
                    border-radius: 10px;
                    text-align: left;
                    padding-left: 20px;
                    font-size: 14px;
                    color: white;
                }
                QPushButton:hover {
                    background-color: rgba(255, 255, 255, 0.1);
                    border: 1px solid #0078d4;
                }
            """
            
        for btn in self.selector_btns:
            btn.setStyleSheet(btn_style)
        
    def select(self, key):
        self.widget_selected.emit(key)
        self.accept()

class LeaderboardWidget(QWidget):
    """Widget to display game leaderboards"""
    def __init__(self, game_key=None, parent=None, auth_manager=None):
        super().__init__(parent)
        self.game_key = game_key
        self.db = Database()
        self.current_theme = "dark" # Default
        self.setup_ui()

    def update_theme(self, theme):
        self.current_theme = theme
        self.refresh()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.NoFrame)
        self.scroll.setStyleSheet("background: transparent;")
        
        self.container = QWidget()
        self.c_layout = QVBoxLayout(self.container)
        self.c_layout.setSpacing(8)
        
        self.refresh()
        
        self.scroll.setWidget(self.container)
        layout.addWidget(self.scroll)

    def refresh(self):
        # Clear existing
        while self.c_layout.count():
            item = self.c_layout.takeAt(0)
            if item.widget(): item.widget().deleteLater()
            
        data = self.db.get_leaderboard(self.game_key) if self.game_key else []
        
        # Theme colors
        if self.current_theme == "light":
            empty_color = "rgba(0,0,0,0.4)"
            row_bg = "rgba(0,0,0,0.05)"
            name_color = "black"
        else:
            empty_color = "rgba(255,255,255,0.4)"
            row_bg = "rgba(255,255,255,0.05)"
            name_color = "white"

        if not data:
            # Show empty state or global stats
            lbl = QLabel("Belum ada skor tercatat.")
            lbl.setStyleSheet(f"color: {empty_color}; font-style: italic;")
            lbl.setAlignment(Qt.AlignCenter)
            self.c_layout.addWidget(lbl)
            return

        for i, (user, score, date) in enumerate(data):
            row = QFrame()
            row.setStyleSheet(f"background: {row_bg}; border-radius: 8px; padding: 10px;")
            r_layout = QHBoxLayout(row)
            
            rank = QLabel(f"#{i+1}")
            rank.setStyleSheet("color: #ffcc00; font-weight: bold; width: 30px;")
            r_layout.addWidget(rank)
            
            name = QLabel(user)
            name.setStyleSheet(f"color: {name_color}; font-weight: bold;")
            r_layout.addWidget(name)
            
            r_layout.addStretch()
            
            pts = QLabel(str(score))
            pts.setStyleSheet("color: #00ff88; font-weight: bold;")
            r_layout.addWidget(pts)
            
            self.c_layout.addWidget(row)
        self.c_layout.addStretch()
