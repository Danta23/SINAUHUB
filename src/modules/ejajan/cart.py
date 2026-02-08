from typing import List, Dict
from dataclasses import dataclass
from .models import Product, OrderItem

class Cart:
    def __init__(self):
        self._items: Dict[int, OrderItem] = {} # product_id -> OrderItem

    def add_item(self, product: Product, quantity: int = 1, note: str = ""):
        if product.id in self._items:
            self._items[product.id].quantity += quantity
        else:
            self._items[product.id] = OrderItem(
                product_id=product.id,
                product_name=product.name,
                quantity=quantity,
                price_per_item=product.price,
                note=note
            )

    def remove_item(self, product_id: int):
        if product_id in self._items:
            del self._items[product_id]

    def clear(self):
        self._items.clear()

    @property
    def items(self) -> List[OrderItem]:
        return list(self._items.values())

    @property
    def total_price(self) -> int:
        return sum(item.quantity * item.price_per_item for item in self._items.values())

    @property
    def total_items(self) -> int:
        return sum(item.quantity for item in self._items.values())
