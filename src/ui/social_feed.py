"""
Social Media Feed Module
Premium, scrollable feed for SINAUHUB with Multimedia Support
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QFrame, QScrollArea, QPushButton, QTextEdit, QFileDialog)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QPixmap, QColor
from src.utils.visuals import FluidBackgroundWidget

class PostCard(QFrame):
    """A single post card in the social feed"""
    def __init__(self, username, content, avatar_text="👤", media=None, parent=None):
        super().__init__(parent)
        self.action_btns = []
        self.setObjectName("postCard")
        self.setMinimumHeight(150)
        self.setStyleSheet("""
            QFrame#postCard {
                background-color: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 15px;
            }
            QFrame#postCard:hover {
                background-color: rgba(255, 255, 255, 0.08);
                border: 1px solid rgba(255, 255, 255, 0.2);
            }
        """)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Header (Avatar + Username)
        header = QHBoxLayout()
        avatar = QLabel(avatar_text)
        avatar.setFixedSize(40, 40)
        avatar.setAlignment(Qt.AlignCenter)
        avatar.setStyleSheet("background-color: #0078d4; color: white; border-radius: 20px; font-size: 18px;")
        header.addWidget(avatar)
        
        user_info = QVBoxLayout()
        self.name_label = QLabel(username)
        self.name_label.setStyleSheet("color: white; font-weight: bold; font-size: 14px;")
        user_info.addWidget(self.name_label)
        self.time_label = QLabel("Baru saja")
        self.time_label.setStyleSheet("color: white; font-size: 11px;")
        user_info.addWidget(self.time_label)
        header.addLayout(user_info)
        header.addStretch()
        self.more_btn = QLabel("⋮")
        self.more_btn.setStyleSheet("color: white;")
        header.addWidget(self.more_btn)
        layout.addLayout(header)
        
        # Content Text
        self.content_label = None
        if content:
            self.content_label = QLabel(content)
            self.content_label.setWordWrap(True)
            self.content_label.setStyleSheet("color: white; font-size: 14px;")
            layout.addWidget(self.content_label)
        
        # Multimedia Render
        if media:
            m_type, m_val = media
            media_frame = QFrame()
            media_frame.setStyleSheet("background: rgba(0,0,0,0.2); border-radius: 10px;")
            m_layout = QVBoxLayout(media_frame)
            
            if m_type == "photo":
                img = QLabel("🖼️ [Foto tersemat]")
                img.setAlignment(Qt.AlignCenter)
                img.setStyleSheet("color: #ffcc00; font-weight: bold; padding: 20px;")
                m_layout.addWidget(img)
            elif m_type == "video":
                vid = QLabel("🎥 [Video tersemat - Klik untuk Putar]")
                vid.setAlignment(Qt.AlignCenter)
                vid.setStyleSheet("color: #00d4ff; font-weight: bold; padding: 20px;")
                m_layout.addWidget(vid)
            elif m_type == "audio":
                aud = QLabel("🎙️ ━━━━●───── 02:45")
                aud.setAlignment(Qt.AlignCenter)
                aud.setStyleSheet("color: #00c853; font-weight: bold; padding: 15px;")
                m_layout.addWidget(aud)
            
            layout.addWidget(media_frame)
            
        # Actions
        actions = QHBoxLayout()
        actions.setSpacing(20)
        self.like_btn = self._create_action_btn("❤️ Suka")
        self.comment_btn = self._create_action_btn("💬 Komentar")
        self.share_btn = self._create_action_btn("🔗 Bagikan")
        for btn in [self.like_btn, self.comment_btn, self.share_btn]: actions.addWidget(btn)
        actions.addStretch()
        layout.addLayout(actions)
    def _create_action_btn(self, text):
        btn = QPushButton(text)
        btn.setStyleSheet("QPushButton { background: transparent; color: rgba(255, 255, 255, 0.6); font-size: 12px; border: none; } QPushButton:hover { color: #ffcc00; }")
        btn.setCursor(Qt.PointingHandCursor)
        self.action_btns.append(btn)
        return btn

    def update_theme(self, theme):
        if theme == "light":
            bg = "rgba(0, 0, 0, 0.05)"
            border = "rgba(0, 0, 0, 0.1)"
            h_bg = "rgba(0, 0, 0, 0.08)"
            h_border = "rgba(0, 0, 0, 0.2)"
            name_color = "black"
            time_color = "black"
            content_color = "black"
            action_color = "black"
        else:
            bg = "rgba(255, 255, 255, 0.05)"
            border = "rgba(255, 255, 255, 0.1)"
            h_bg = "rgba(255, 255, 255, 0.08)"
            h_border = "rgba(255, 255, 255, 0.2)"
            name_color = "white"
            time_color = "white"
            content_color = "white"
            action_color = "white"

        self.setStyleSheet(f"""
            QFrame#postCard {{
                background-color: {bg};
                border: 1px solid {border};
                border-radius: 15px;
            }}
            QFrame#postCard:hover {{
                background-color: {h_bg};
                border: 1px solid {h_border};
            }}
        """)
        self.name_label.setStyleSheet(f"color: {name_color}; font-weight: bold; font-size: 14px;")
        self.time_label.setStyleSheet(f"color: {time_color}; font-size: 11px;")
        self.more_btn.setStyleSheet(f"color: {name_color};")
        if self.content_label:
            self.content_label.setStyleSheet(f"color: {content_color}; font-size: 14px;")
        for btn in self.action_btns:
            btn.setStyleSheet(f"QPushButton {{ background: transparent; color: {action_color}; font-size: 12px; border: none; }} QPushButton:hover {{ color: #ffcc00; }}")

class SocialFeed(QWidget):
    """Modern Social Media Feed for SINAUHUB with Multimedia"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.attached_media = None
        self.setup_ui()
    
    def setup_ui(self):
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        self.bg = FluidBackgroundWidget(self, blob_count=6)
        self.main_layout.addWidget(self.bg)
        self.container = QVBoxLayout(self.bg)
        self.container.setContentsMargins(30, 20, 30, 0)
        
        # Title
        self.title_label = QLabel("Feed SINAUHUB")
        self.title_label.setStyleSheet("color: white; font-size: 24px; font-weight: bold;")
        self.container.addWidget(self.title_label)
        
        # Scroll Area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("background: transparent;")
        
        scroll_content = QWidget()
        scroll_content.setStyleSheet("background: transparent;")
        self.feed_layout = QVBoxLayout(scroll_content)
        self.feed_layout.setContentsMargins(0, 0, 20, 20)
        self.feed_layout.setSpacing(20)
        
        # Create Post Box
        self.setup_post_box()
        
        # Mock Posts
        self.cards = []
        self.add_post("Admin SinauHub", "Selamat datang di SinauHub! Sekarang Anda bisa mengunggah multimedia.", "🎓")
        self.add_post("Danta River", "Lihat foto pemandangan sekolah hari ini!", "👨‍💻", media=("photo", "img.jpg"))
        self.add_post("Guru BK", "Simak video penjelasan tata tertib terbaru.", "📜", media=("video", "vid.mp4"))
        self.add_post("Siti Aminah", "Podcast belajar bahasa Inggris episode 1.", "🎙️", media=("audio", "aud.mp3"))
            
        self.feed_layout.addStretch()
        scroll.setWidget(scroll_content)
        self.container.addWidget(scroll)

    def setup_post_box(self):
        self.post_box = QFrame()
        self.post_box.setStyleSheet("background-color: rgba(255, 255, 255, 0.08); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 15px;")
        box_layout = QVBoxLayout(self.post_box)
        
        self.post_input = QTextEdit()
        self.post_input.setPlaceholderText("Apa yang ingin Anda bagikan?")
        self.post_input.setFixedHeight(70)
        self.post_input.setStyleSheet("background: transparent; border: none; color: white; font-size: 14px;")
        box_layout.addWidget(self.post_input)
        
        # Media indicator
        self.media_indicator = QLabel("")
        self.media_indicator.setStyleSheet("color: #ffcc00; font-size: 11px;")
        box_layout.addWidget(self.media_indicator)
        
        btns_row = QHBoxLayout()
        self.action_btns = []
        for icon, name, key in [("📷", "Foto", "photo"), ("🎥", "Video", "video"), ("🎙️", "Suara", "audio")]:
            btn = QPushButton(f"{icon} {name}")
            btn.setStyleSheet("QPushButton { background: transparent; color: rgba(255,255,255,0.7); } QPushButton:hover { color: white; }")
            btn.clicked.connect(lambda checked, k=key: self.attach_media(k))
            btns_row.addWidget(btn)
            self.action_btns.append(btn)
        
        btns_row.addStretch()
        post_btn = QPushButton("Posting")
        post_btn.setFixedSize(100, 32)
        post_btn.clicked.connect(self.create_post)
        post_btn.setStyleSheet("background-color: #0078d4; color: white; border-radius: 6px; font-weight: bold;")
        btns_row.addWidget(post_btn)
        box_layout.addLayout(btns_row)
        self.feed_layout.addWidget(self.post_box)

    def attach_media(self, m_type):
        self.attached_media = (m_type, "simulated_path")
        self.media_indicator.setText(f"✓ {m_type.capitalize()} terlampir")

    def create_post(self):
        txt = self.post_input.toPlainText().strip()
        if txt or self.attached_media:
            self.add_post("Anda", txt, "👤", media=self.attached_media)
            self.post_input.clear()
            self.attached_media = None
            self.media_indicator.setText("")

    def add_post(self, user, content, avatar, media=None):
        card = PostCard(user, content, avatar, media)
        self.feed_layout.insertWidget(1, card)
        self.cards.append(card)

    def update_theme(self, theme):
        if theme == "light":
            self.bg.bg_color = QColor(240, 240, 245)
            self.title_label.setStyleSheet("color: black; font-size: 24px; font-weight: bold;")
            self.post_input.setStyleSheet("background: transparent; border: none; color: black; font-size: 14px;")
            self.post_box.setStyleSheet("background-color: rgba(0, 0, 0, 0.05); border: 1px solid rgba(0, 0, 0, 0.1); border-radius: 15px;")
            for btn in self.action_btns:
                btn.setStyleSheet("QPushButton { background: transparent; color: rgba(0,0,0,0.7); } QPushButton:hover { color: black; }")
        else:
            self.bg.bg_color = QColor(10, 15, 30)
            self.title_label.setStyleSheet("color: white; font-size: 24px; font-weight: bold;")
            self.post_input.setStyleSheet("background: transparent; border: none; color: white; font-size: 14px;")
            self.post_box.setStyleSheet("background-color: rgba(255, 255, 255, 0.08); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 15px;")
            for btn in self.action_btns:
                btn.setStyleSheet("QPushButton { background: transparent; color: rgba(255,255,255,0.7); } QPushButton:hover { color: white; }")
            
        for card in self.cards:
            card.update_theme(theme)
