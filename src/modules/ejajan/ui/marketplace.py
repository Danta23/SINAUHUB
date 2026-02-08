# -*- coding: utf-8 -*-
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QGridLayout, QLabel, 
                             QScrollArea, QPushButton, QFrame, QHBoxLayout, QMessageBox)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QPixmap, QFont
from ..models import Product
from ..cart import Cart
from .checkout_dialog import CheckoutDialog
from src.resources.styles import StyleManager
from src.utils.visuals import FluidBackgroundWidget

class MarketplaceView(QWidget):
    def __init__(self, parent=None, theme='dark'):
        super().__init__(parent)
        self.theme = theme
        self.style_manager = StyleManager()
        self.cart = Cart()
        self.products = self._get_mock_products()
        self.setup_ui()
        self._apply_theme()

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Animated Fluid Background
        self.bg = FluidBackgroundWidget(self, blob_count=6, theme=self.theme)
        main_layout.addWidget(self.bg)
        
        # Container for content on top of background
        self.container = QVBoxLayout(self.bg)
        self.container.setContentsMargins(20, 20, 20, 20)
        self.container.setSpacing(15)
        
        # Header
        header_layout = QHBoxLayout()
        self.title_label = QLabel("E-Jajan Canteen")
        self.title_label.setFont(QFont("Segoe UI", 24, QFont.Bold))
        header_layout.addWidget(self.title_label)
        header_layout.addStretch()
        
        self.cart_btn = QPushButton(f"🛒 Cart ({self.cart.total_items})")
        self.cart_btn.clicked.connect(self.show_cart)
        header_layout.addWidget(self.cart_btn)
        self.container.addLayout(header_layout)
        
        # Scroll Area for Products
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")
        
        self.content_widget = QWidget()
        self.content_widget.setStyleSheet("background: transparent;")
        self.grid_layout = QGridLayout(self.content_widget)
        self.grid_layout.setSpacing(20)
        
        # Render Products
        row, col = 0, 0
        for product in self.products:
            card = self._create_product_card(product)
            self.grid_layout.addWidget(card, row, col)
            
            col += 1
            if col > 2: # 3 columns
                col = 0
                row += 1
                
        scroll.setWidget(self.content_widget)
        self.container.addWidget(scroll)
    
    def _apply_theme(self):
        """Apply theme colors to all UI elements"""
        if self.theme == 'dark':
            # Dark theme colors
            bg_color = "#0a0a0a"
            text_color = "#ffffff"
            secondary_text = "#aaa"
            card_bg = "rgba(45, 45, 45, 0.4)"
            card_hover = "rgba(45, 45, 45, 0.6)"
            card_border = "rgba(255, 255, 255, 0.1)"
            button_color = "#0078d4"
            button_hover = "#00aaff"
        else:
            # Light theme colors
            bg_color = "#f0f0f0"
            text_color = "#000000"
            secondary_text = "#666"
            card_bg = "rgba(255, 255, 255, 0.6)"
            card_hover = "rgba(255, 255, 255, 0.8)"
            card_border = "rgba(0, 0, 0, 0.1)"
            button_color = "#0078d4"
            button_hover = "#00aaff"
        
        self.setStyleSheet(f"QWidget {{ background-color: {bg_color}; color: {text_color}; }}")
        
        # Update cart button
        self.cart_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {button_color};
                color: white;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
                border: none;
            }}
            QPushButton:hover {{
                background-color: {button_hover};
            }}
        """)
        
        # Update title color
        if hasattr(self, 'title_label'):
            self.title_label.setStyleSheet(f"color: {button_color}; background: transparent; border: none; font-weight: bold;")

    def _create_product_card(self, product: Product) -> QFrame:
        # Theme-aware styling
        if self.theme == 'dark':
            card_bg = "rgba(45, 45, 45, 0.4)"
            card_hover = "rgba(45, 45, 45, 0.6)"
            card_border = "rgba(255, 255, 255, 0.1)"
            card_hover_border = "rgba(0, 120, 212, 0.5)"
            text_color = "#ffffff"
            secondary_text = "#aaa"
            button_text = "#0078d4"
            button_hover_color = "rgba(0, 120, 212, 0.3)"
            image_bg = "#333"
        else:
            card_bg = "rgba(255, 255, 255, 0.5)"
            card_hover = "rgba(255, 255, 255, 0.7)"
            card_border = "rgba(0, 0, 0, 0.1)"
            card_hover_border = "rgba(0, 120, 212, 0.4)"
            text_color = "#000000"
            secondary_text = "#666"
            button_text = "#0078d4"
            button_hover_color = "rgba(0, 120, 212, 0.2)"
            image_bg = "#e0e0e0"
        
        card = QFrame()
        card.setFixedSize(250, 320)
        card.setStyleSheet(f"""
            QFrame {{
                background-color: {card_bg};
                border: 1px solid {card_border};
                border-radius: 12px;
                padding: 10px;
            }}
            QFrame:hover {{
                background-color: {card_hover};
                border: 1px solid {card_hover_border};
            }}
        """)
        
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(0, 0, 0, 0)
        card_layout.setSpacing(8)
        
        # Image Placeholder
        image_label = QLabel()
        image_label.setFixedSize(230, 150)
        image_label.setStyleSheet(f"background-color: {image_bg}; border-radius: 8px;")
        image_label.setAlignment(Qt.AlignCenter)
        image_label.setText("🍲")
        image_label.setFont(QFont("Segoe UI", 40))
        card_layout.addWidget(image_label, alignment=Qt.AlignCenter)
        
        # Info
        name_label = QLabel(product.name)
        name_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        name_label.setWordWrap(True)
        name_label.setStyleSheet(f"color: {text_color}; border: none; background: transparent;")
        card_layout.addWidget(name_label)
        
        desc_label = QLabel(product.description)
        desc_label.setStyleSheet(f"color: {secondary_text}; border: none; background: transparent;")
        desc_label.setWordWrap(True)
        card_layout.addWidget(desc_label)
        
        # Price & Add Button
        bottom_layout = QHBoxLayout()
        price_label = QLabel(f"Rp {product.price:,}")
        price_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        price_label.setStyleSheet(f"color: {button_text}; border: none; background: transparent;")
        
        add_btn = QPushButton("Add")
        add_btn.setCursor(Qt.PointingHandCursor)
        add_btn.clicked.connect(lambda: self.add_to_cart(product))
        add_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {button_hover_color};
                color: {button_text};
                border: none;
                border-radius: 4px;
                padding: 5px 15px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: rgba(0, 120, 212, 0.4);
            }}
        """)
        
        bottom_layout.addWidget(price_label)
        bottom_layout.addStretch()
        bottom_layout.addWidget(add_btn)
        card_layout.addLayout(bottom_layout)
        
        return card

    def add_to_cart(self, product: Product):
        self.cart.add_item(product)
        self.cart_btn.setText(f"🛒 Cart ({self.cart.total_items})")
        
        # Simple feedback
        # QMessageBox.information(self, "Added", f"{product.name} added to cart")

    def show_cart(self):
        if not self.cart.items:
             QMessageBox.warning(self, "Empty Cart", "Your cart is empty.")
             return
             
        dialog = CheckoutDialog(self.cart, self)
        if dialog.exec_():
            self.cart.clear()
            self.cart_btn.setText(f"🛒 Cart ({self.cart.total_items})")

    def _get_mock_products(self):
        return [
            Product(1, 1, "Nasi Goreng Spesial", "Nasi goreng dengan telur dan ayam suwir", 15000, "", 10, "Food"),
            Product(2, 1, "Mie Ayam Bakso", "Mie ayam dengan topping bakso sapi", 12000, "", 15, "Food"),
            Product(3, 1, "Es Teh Manis", "Teh manis dingin segar", 3000, "", 50, "Drink"),
            Product(4, 2, "Aqua Botol", "Air mineral 600ml", 4000, "", 100, "Drink"),
            Product(5, 2, "Roti Bakar Coklat", "Roti bakar dengan selai coklat", 8000, "", 20, "Snack"),
        ]
    
    def update_theme(self, theme: str):
        """Update theme colors for all UI elements"""
        self.theme = theme
        
        # Update background theme and colors
        if hasattr(self, 'bg'):
            self.bg.set_theme(theme)
        
        self._apply_theme()
        
        # Re-render all product cards with new theme
        while self.grid_layout.count():
            item = self.grid_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        
        row, col = 0, 0
        for product in self.products:
            card = self._create_product_card(product)
            self.grid_layout.addWidget(card, row, col)
            
            col += 1
            if col > 2:
                col = 0
                row += 1
