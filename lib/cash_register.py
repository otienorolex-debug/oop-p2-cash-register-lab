#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        self.total = 0
        self.items = []
        self.previous_transactions = []
        self._discount_applied = False
        self._discount = 0
        self.discount = discount

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if type(value) is not int or not 0 <= value <= 100:
            print("Not valid discount")
            return

        self._discount = value
        if self._discount_applied:
            self._update_total()

    def add_item(self, item, price, quantity=1):
        self.previous_transactions.append({
            "item": item,
            "price": price,
            "quantity": quantity,
        })
        self.items.extend([item] * quantity)
        self._update_total()

    def apply_discount(self):
        if not self.previous_transactions:
            print("There is no discount to apply.")
            return

        self._discount_applied = True
        self._update_total()
        print(f"After the discount, the total comes to ${self.total:g}.")

    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        transaction = self.previous_transactions.pop()
        quantity = transaction["quantity"]
        if quantity:
            del self.items[-quantity:]
        self._update_total()

    def _update_total(self):
        # Rebuild from history so voiding after a discount recalculates the total.
        subtotal = sum(
            transaction["price"] * transaction["quantity"]
            for transaction in self.previous_transactions
        )
        if self._discount_applied:
            subtotal *= (100 - self.discount) / 100
        self.total = round(subtotal, 2)
