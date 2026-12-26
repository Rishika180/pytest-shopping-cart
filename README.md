# Shopping Cart: Unit Testing with pytest

A small Python project to practice unit testing with pytest.

## What it covers
- `ShoppingCart` class: add items, get items, cart size, max-size limit, total price
- Tests with pytest fixtures
- Exception testing (`pytest.raises`) for the cart overflow case
- Mocking an item price database with `unittest.mock.Mock` and `side_effect`, so the tests don't depend on a real database

## Project structure
```
shopping_cart.py        # ShoppingCart class
item_database.py        # ItemDatabase interface (mocked in tests)
test_shopping_cart.py   # pytest tests
```

## Run the tests
```
pip install pytest
pytest -v
```

## Tests
| Test | Checks |
|------|--------|
| `test_can_add_items_to_cart` | Cart size increases when items are added |
| `test_check_if_items_are_added` | Added items are returned in order |
| `test_when_added_more_than_max_size` | `OverflowError` when the cart is full |
| `test_get_total_price` | Total price is correct using a mocked database |

## Tech
Python 3.13, pytest