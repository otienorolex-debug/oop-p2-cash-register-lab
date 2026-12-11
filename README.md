# Cash Register

A Python cash-register model that records purchases, applies a percentage discount, and voids the most recent transaction.

## Features

- Add an item with its unit price and optional quantity.
- Track the running total, item list, and transaction history.
- Apply a validated integer discount from 0% to 100%.
- Void the last transaction and recalculate the total, including after a discount.

## Usage

```python
from lib.cash_register import CashRegister

register = CashRegister(discount=20)
register.add_item("Notebook", 5.00, quantity=2)
register.add_item("Pen", 1.50)
register.apply_discount()

print(register.total)  # 9.2
print(register.items)  # ['Notebook', 'Notebook', 'Pen']
register.void_last_transaction()
print(register.total)  # 8.0
```

An invalid discount prints `Not valid discount` and leaves the previous valid value unchanged. Applying a discount or voiding a transaction on an empty register prints an explanatory message.

## Run the tests

Install the Python dependencies from `Pipfile` and run the test suite:

```bash
pipenv install
pipenv run pytest
```

This project is a Python model with no graphical interface, so it has no application screenshot; the example above shows its behavior.
