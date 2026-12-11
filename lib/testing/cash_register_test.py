#!/usr/bin/env python3

from cash_register import CashRegister


class TestCashRegister:
    '''CashRegister in cash_register.py'''

    def setup_method(self):
        self.cash_register = CashRegister()
        self.cash_register_with_discount = CashRegister(20)

    def test_discount_attribute(self):
        '''takes one optional argument, a discount, on initialization.'''
        assert(self.cash_register.discount == 0)
        assert(self.cash_register_with_discount.discount == 20)

    def test_total_attribute(self):
        '''sets an instance variable total to zero on initialization.'''
        assert(self.cash_register.total == 0)
        assert(self.cash_register_with_discount.total == 0)

    def test_items_attribute(self):
        '''sets an instance variable items to empty list on initialization.'''
        assert(self.cash_register.items == [])
        assert(self.cash_register_with_discount.items == [])

    def test_add_item(self):
        '''accepts a title and a price and increases the total.'''
        self.cash_register.add_item("eggs", 0.98)
        assert(self.cash_register.total == 0.98)

    def test_add_item_optional_quantity(self):
        '''also accepts an optional quantity.'''
        self.cash_register.add_item("book", 5.00, 3)
        assert(self.cash_register.total == 15.00)

    def test_add_item_with_multiple_items(self):
        '''doesn"t forget about the previous total'''
        self.cash_register.add_item("Lucky Charms", 4.5)
        assert(self.cash_register.total == 4.5)
        self.cash_register.add_item("Ritz Crackers", 5.0)
        assert(self.cash_register.total == 9.5)
        self.cash_register.add_item("Justin's Peanut Butter Cups", 2.50, 2)
        assert(self.cash_register.total == 14.5)

    def test_apply_discount(self):
        '''applies the discount to the total price.'''
        self.cash_register_with_discount.add_item("macbook air", 1000)
        self.cash_register_with_discount.apply_discount()   
        assert(self.cash_register_with_discount.total == 800)

    def test_apply_discount_success_message(self, capsys):
        '''prints success message with updated total'''
        self.cash_register_with_discount.add_item("macbook air", 1000)
        self.cash_register_with_discount.apply_discount()
        assert capsys.readouterr().out == "After the discount, the total comes to $800.\n"

    def test_apply_discount_reduces_total(self):
        '''reduces the total'''
        self.cash_register_with_discount.add_item("macbook air", 1000)
        self.cash_register_with_discount.apply_discount()
        assert(self.cash_register_with_discount.total == 800)

    def test_apply_discount_when_no_discount(self, capsys):
        '''prints a string error message that there is no discount to apply'''
        self.cash_register.apply_discount()
        assert capsys.readouterr().out == "There is no discount to apply.\n"

    def test_items_list_without_multiples(self):
        '''returns an array containing all items that have been added'''
        new_register = CashRegister()
        new_register.add_item("eggs", 1.99)
        new_register.add_item("tomato", 1.76)
        assert(new_register.items == ["eggs", "tomato"])

    def test_items_list_with_multiples(self):
        '''returns an array containing all items that have been added, including multiples'''
        new_register = CashRegister()
        new_register.add_item("eggs", 1.99, 2)
        new_register.add_item("tomato", 1.76, 3)
        assert(new_register.items == ["eggs", "eggs", "tomato", "tomato", "tomato"])

    def test_previous_transactions_records_item_price_and_quantity(self):
        self.cash_register.add_item("eggs", 1.99, 2)
        assert self.cash_register.previous_transactions == [
            {"item": "eggs", "price": 1.99, "quantity": 2}
        ]

    def test_invalid_discount_keeps_previous_valid_value(self, capsys):
        register = CashRegister(20)
        register.discount = 101
        register.discount = 20.5
        assert register.discount == 20
        assert capsys.readouterr().out == "Not valid discount\nNot valid discount\n"

    def test_discount_accepts_zero_and_one_hundred(self):
        self.cash_register.discount = 0
        assert self.cash_register.discount == 0
        self.cash_register.discount = 100
        assert self.cash_register.discount == 100

    def test_discount_is_not_applied_more_than_once(self):
        self.cash_register_with_discount.add_item("laptop", 100)
        self.cash_register_with_discount.apply_discount()
        self.cash_register_with_discount.apply_discount()
        assert self.cash_register_with_discount.total == 80

    def test_void_last_transaction(self):
        '''subtracts the last item from the total'''
        self.cash_register.add_item("apple", 0.99)
        self.cash_register.add_item("tomato", 1.76)
        self.cash_register.void_last_transaction()
        assert self.cash_register.total == 0.99

    def test_void_last_transaction_with_multiples(self):
        '''returns the total to 0.0 if all items have been removed'''
        self.cash_register.add_item("tomato", 1.76, 2)
        self.cash_register.void_last_transaction()
        assert self.cash_register.total == 0.0

    def test_void_last_transaction_updates_items_and_history(self):
        self.cash_register.add_item("apple", 0.99)
        self.cash_register.add_item("tomato", 1.76, 2)
        self.cash_register.void_last_transaction()
        assert self.cash_register.items == ["apple"]
        assert self.cash_register.previous_transactions == [
            {"item": "apple", "price": 0.99, "quantity": 1}
        ]

    def test_void_last_transaction_after_discount_recalculates_total(self):
        self.cash_register_with_discount.add_item("apple", 5)
        self.cash_register_with_discount.add_item("tomato", 5)
        self.cash_register_with_discount.apply_discount()
        self.cash_register_with_discount.void_last_transaction()
        assert self.cash_register_with_discount.total == 4
        assert self.cash_register_with_discount.items == ["apple"]

    def test_void_last_transaction_when_empty(self, capsys):
        self.cash_register.void_last_transaction()
        assert capsys.readouterr().out == "There is no transaction to void.\n"