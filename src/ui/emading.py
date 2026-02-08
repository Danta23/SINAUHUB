"""
E-Mading Module
Digital Bulletin Board (Information System) for SINAUHUB
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QFrame, QScrollArea, QPushButton, QGridLayout)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QPixmap, QColor
from src.utils.visuals import FluidBackgroundWidget

class MadingCard(QFrame):
    """A card representing an announcement on the board"""
    def __init__(self, category, title, content, date, color="#0078d4", parent=None):
        super().__init__(parent)
        self.color = color
        self.setObjectName("madingCard")
        self.setMinimumHeight(250)
        self.setStyleSheet(f"""
            QFrame#madingCard {{
                background-color: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-top: 5px solid {color};
                border-radius: 12px;
            }}
            QFrame#madingCard:hover {{
                background-color: rgba(255, 255, 255, 0.08);
                border: 1px solid rgba(255, 255, 255, 0.2);
                border-top: 5px solid {color};
            }}
        """)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(10)
        
        self.cat_label = QLabel(category.upper())
        self.cat_label.setStyleSheet(f"color: {color}; font-weight: bold; font-size: 10px;")
        layout.addWidget(self.cat_label)
        
        self.title_label = QLabel(title)
        self.title_label.setWordWrap(True)
        self.title_label.setStyleSheet("color: white; font-weight: bold; font-size: 18px;")
        layout.addWidget(self.title_label)
        
        self.content_label = QLabel(content)
        self.content_label.setWordWrap(True)
        self.content_label.setStyleSheet("color: white; font-size: 13px; line-height: 1.4;")
        layout.addWidget(self.content_label)
        
        layout.addStretch()
        
        footer = QHBoxLayout()
        self.date_label = QLabel(date)
        self.date_label.setStyleSheet("color: white; font-size: 11px;")
        footer.addWidget(self.date_label)
        
        self.read_btn = QPushButton("Baca Selengkapnya")
        self.read_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                color: #ffcc00;
                font-weight: bold;
                border: none;
                font-size: 12px;
            }
            QPushButton:hover {
                text-decoration: underline;
            }
        """)
        self.read_btn.setCursor(Qt.PointingHandCursor)
        footer.addStretch()
        footer.addWidget(self.read_btn)
        layout.addLayout(footer)

    def update_theme(self, theme):
        if theme == "light":
            bg = "rgba(0, 0, 0, 0.05)"
            border = "rgba(0, 0, 0, 0.1)"
            h_bg = "rgba(0, 0, 0, 0.08)"
            h_border = "rgba(0, 0, 0, 0.2)"
            t_color = "black"
            c_color = "black"
            d_color = "black"
        else:
            bg = "rgba(255, 255, 255, 0.05)"
            border = "rgba(255, 255, 255, 0.1)"
            h_bg = "rgba(255, 255, 255, 0.08)"
            h_border = "rgba(255, 255, 255, 0.2)"
            t_color = "white"
            c_color = "white"
            d_color = "white"

        self.setStyleSheet(f"""
            QFrame#madingCard {{
                background-color: {bg};
                border: 1px solid {border};
                border-top: 5px solid {self.color};
                border-radius: 12px;
            }}
            QFrame#madingCard:hover {{
                background-color: {h_bg};
                border: 1px solid {h_border};
                border-top: 5px solid {self.color};
            }}
        """)
        self.title_label.setStyleSheet(f"color: {t_color}; font-weight: bold; font-size: 18px;")
        self.content_label.setStyleSheet(f"color: {c_color}; font-size: 13px; line-height: 1.4;")
        self.date_label.setStyleSheet(f"color: {d_color}; font-size: 11px;")

class EMading(QWidget):
    """Premium Digital Bulletin Board for SINAUHUB"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
    
    def setup_ui(self):
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        # Background
        self.bg = FluidBackgroundWidget(self, blob_count=5)
        self.main_layout.addWidget(self.bg)
        
        # Content Container
        self.container = QVBoxLayout(self.bg)
        self.container.setContentsMargins(40, 40, 40, 0)
        self.container.setSpacing(30)
        
        # Header
        header = QHBoxLayout()
        title_section = QVBoxLayout()
        self.title_label = QLabel("E-Mading (Informasi)")
        self.title_label.setStyleSheet("color: white; font-size: 32px; font-weight: bold;")
        title_section.addWidget(self.title_label)
        
        self.subtitle_label = QLabel("Pusat informasi dan pengumuman terbaru di lingkungan sekolah.")
        self.subtitle_label.setStyleSheet("color: white; font-size: 14px;")
        title_section.addWidget(self.subtitle_label)
        header.addLayout(title_section)
        
        header.addStretch()
        
        self.search_btn = QPushButton("🔍 Cari Pengumuman")
        self.search_btn.setFixedSize(180, 40)
        self.search_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(255, 255, 255, 0.1);
                color: white;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.2);
            }
        """)
        header.addWidget(self.search_btn)
        self.container.addLayout(header)
        
        # Grid Area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("background: transparent;")
        
        scroll_content = QWidget()
        scroll_content.setStyleSheet("background: transparent;")
        grid_layout = QGridLayout(scroll_content)
        grid_layout.setSpacing(25)
        grid_layout.setContentsMargins(0, 0, 0, 20)
        
        announcements = [
            ("Penting", "Jadwal Ujian Akhir Semester Ganjil", "Pelaksanaan ujian akan dimulai pada tanggal 15 Desember. Harap persiapkan diri dengan baik.", "01 Des 2025", "#e74c3c"),
            ("Prestasi", "Selamat! Tim Robotik Juara 1 Nasional", "Kebanggaan bagi sekolah kita, tim robotik berhasil meraih juara pertama di ajang KRI 2025.", "28 Nov 2025", "#f1c40f"),
            ("Event", "Pentas Seni & Bazar Sekolah 2025", "Mari meriahkan acara tahunan kita yang akan diadakan di lapangan utama pada hari Sabtu besok.", "25 Nov 2025", "#2ecc71"),
            ("Lomba", "Pendaftaran National Science Olympiad", "Bagi siswa yang berminat mengikuti olimpiade sains, pendaftaran telah dibuka hingga akhir pekan ini.", "20 Nov 2025", "#0078d4"),
            ("Edukasi", "Workshop Literasi Digital & AI", "Ikuti workshop menarik tentang penggunaan AI yang bijak untuk membantu proses belajar mengajar.", "15 Nov 2025", "#9b59b6"),
            ("Info", "Perubahan Jam Operasional Perpustakaan", "Selama masa ujian, perpustakaan akan buka lebih lama hingga jam 18.00 setiap harinya.", "10 Nov 2025", "#34495e")
        ]
        
        self.cards = []
        for i, (cat, title, content, date, color) in enumerate(announcements):
            card = MadingCard(cat, title, content, date, color)
            grid_layout.addWidget(card, i // 3, i % 3)
            self.cards.append(card)
            
        grid_layout.setRowStretch(grid_layout.rowCount(), 1)
        grid_layout.setColumnStretch(3, 1)
        
        scroll.setWidget(scroll_content)
        self.container.addWidget(scroll)

    def update_theme(self, theme):
        """Update mading theme"""
        if theme == "light":
            self.bg.bg_color = QColor(240, 240, 245)
            self.title_label.setStyleSheet("color: black; font-size: 32px; font-weight: bold;")
            self.subtitle_label.setStyleSheet("color: black; font-size: 14px;")
            self.search_btn.setStyleSheet("""
                QPushButton {
                    background-color: rgba(0, 0, 0, 0.05);
                    color: black;
                    border-radius: 8px;
                    border: 1px solid rgba(0,0,0,0.1);
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: rgba(0, 0, 0, 0.1);
                }
            """)
        else:
            self.bg.bg_color = QColor(10, 15, 30)
            self.title_label.setStyleSheet("color: white; font-size: 32px; font-weight: bold;")
            self.subtitle_label.setStyleSheet("color: white; font-size: 14px;")
            self.search_btn.setStyleSheet("""
                QPushButton {
                    background-color: rgba(255, 255, 255, 0.1);
                    color: white;
                    border-radius: 8px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: rgba(255, 255, 255, 0.2);
                }
            """)
            
        for card in self.cards:
            card.update_theme(theme)
