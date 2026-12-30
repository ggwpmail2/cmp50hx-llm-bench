from .money import round_money
from .tax import vat

BULK_QTY = 10
BULK_DISCOUNT = 0.10


class Cart:
    def __init__(self):
        self.items = []

    def add(self, name, price, qty=1):
        self.items.append((name, price, qty))

    def line_total(self, price, qty):
        total = price * qty
        if qty >= BULK_QTY:
            total = total * (1 - BULK_DISCOUNT)
        return round_money(total)

    def subtotal(self):
        return round_money(sum(p * q for _, p, q in self.items))

    def discounted(self):
        return round_money(sum(self.line_total(p, q) for _, p, q in self.items))

    def tax(self):
        return vat(self.discounted())

    def total(self):
        return round_money(self.discounted() + self.tax())
