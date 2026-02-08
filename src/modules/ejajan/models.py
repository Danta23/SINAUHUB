from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime
from enum import Enum

class OrderStatus(Enum):
    PENDING = "pending"
    PREPARING = "preparing"
    DELIVERING = "delivering"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

class PaymentMethod(Enum):
    CASH = "cash"
    QRIS = "qris"
    BELAJAR_PAY = "belajar_pay"

@dataclass
class Vendor:
    id: int
    name: str
    description: str
    image_path: str
    is_open: bool = True
    rating: float = 0.0

@dataclass
class Product:
    id: int
    vendor_id: int
    name: str
    description: str
    price: int
    image_path: str
    stock: int
    category: str
    is_available: bool = True

@dataclass
class OrderItem:
    product_id: int
    product_name: str
    quantity: int
    price_per_item: int
    note: str = ""

@dataclass
class Order:
    id: str
    user_id: int
    user_name: str
    vendor_id: int
    items: List[OrderItem]
    total_amount: int
    delivery_location: str  # e.g., "Class X-8"
    status: OrderStatus
    payment_method: PaymentMethod
    created_at: datetime
    updated_at: datetime
    note: str = ""
