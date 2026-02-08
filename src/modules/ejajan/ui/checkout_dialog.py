from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QTableWidget, QTableWidgetItem, QLineEdit, 
                             QComboBox, QPushButton, QFormLayout, QRadioButton, QButtonGroup, QMessageBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from ..cart import Cart
from ..models import Order, OrderStatus, PaymentMethod

class CheckoutDialog(QDialog):
    def __init__(self, cart: Cart, parent=None):
        super().__init__(parent)
        self.cart = cart
        self.setWindowTitle("Checkout - E-Jajan")
        self.setFixedWidth(500)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Title
        title = QLabel("Checkout")
        title.setFont(QFont("Segoe UI", 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Order Summary
        layout.addWidget(QLabel("Order Summary:"))
        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Item", "Qty", "Price"])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.load_items()
        layout.addWidget(self.table)
        
        # Total
        self.total_label = QLabel(f"Total: Rp {self.cart.total_price:,}")
        self.total_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        self.total_label.setAlignment(Qt.AlignRight)
        layout.addWidget(self.total_label)
        
        layout.addSpacing(10)
        
        # Delivery Details
        form_layout = QFormLayout()
        
        self.location_input = QLineEdit()
        self.location_input.setPlaceholderText("e.g. Class X-8")
        form_layout.addRow("Delivery Location:", self.location_input)
        
        self.note_input = QLineEdit()
        self.note_input.setPlaceholderText("Optional notes for seller")
        form_layout.addRow("Note:", self.note_input)
        
        layout.addLayout(form_layout)
        
        layout.addSpacing(10)
        
        # Payment Method
        layout.addWidget(QLabel("Payment Method:"))
        self.payment_group = QButtonGroup()
        
        self.radio_cod = QRadioButton("Cash on Delivery (COD)")
        self.radio_cod.setChecked(True)
        self.payment_group.addButton(self.radio_cod)
        layout.addWidget(self.radio_cod)
        
        self.radio_qris = QRadioButton("QRIS / E-Wallet")
        self.payment_group.addButton(self.radio_qris)
        layout.addWidget(self.radio_qris)
        
        self.radio_belajar = QRadioButton("BelajarPay (Points)")
        self.payment_group.addButton(self.radio_belajar)
        layout.addWidget(self.radio_belajar)
        
        layout.addSpacing(20)
        
        # Buttons
        btn_layout = QHBoxLayout()
        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(self.reject)
        
        place_order_btn = QPushButton("Place Order")
        place_order_btn.setStyleSheet("""
            background-color: #0078d4;
            color: white;
            padding: 8px 16px;
            font-weight: bold;
            border-radius: 4px;
        """)
        place_order_btn.clicked.connect(self.place_order)
        
        btn_layout.addWidget(cancel_btn)
        btn_layout.addWidget(place_order_btn)
        layout.addLayout(btn_layout)

    def load_items(self):
        self.table.setRowCount(len(self.cart.items))
        for row, item in enumerate(self.cart.items):
            self.table.setItem(row, 0, QTableWidgetItem(f"{item.product_name}"))
            self.table.setItem(row, 1, QTableWidgetItem(str(item.quantity)))
            price = item.quantity * item.price_per_item
            self.table.setItem(row, 2, QTableWidgetItem(f"Rp {price:,}"))

    def place_order(self):
        location = self.location_input.text().strip()
        if not location:
            QMessageBox.warning(self, "Missing Info", "Please enter your delivery location (e.g. Class X-8)")
            return

        payment_method = "COD"
        if self.radio_qris.isChecked():
            payment_method = "QRIS"
        elif self.radio_belajar.isChecked():
            payment_method = "BelajarPay"

        # Mock Order Placement
        msg = f"""
Order Placed Successfully!

Location: {location}
Payment: {payment_method}
Total: Rp {self.cart.total_price:,}

Use SINAUHUB logic to track status.
        """
        QMessageBox.information(self, "Success", msg)
        self.accept()
