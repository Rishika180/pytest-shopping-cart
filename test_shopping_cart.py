from item_database import ItemDatabase
from shopping_cart import ShoppingCart
from unittest.mock import Mock
import pytest


@pytest.fixture
def cart():
    return ShoppingCart(5)
def test_can_add_items_to_cart(cart):
    cart.add_items("Apple")
    cart.add_items("Banana")
    assert cart.size() == 2

def test_check_if_items_are_added(cart):
    cart.add_items("Apple")
    cart.add_items("Banana")
    assert cart.get_items() == ["Apple", "Banana"]


def test_when_added_more_than_max_size(cart):
    
    for _ in range(5):
        cart.add_items("Apple")
    
    with pytest.raises(OverflowError):
        cart.add_items("Cherry")


def mock_get_item(item:str):
    if item == "Apple":
        return 1.0
    if item == "Orange":
        return 2.5

def test_get_total_price(cart):
    
    print("Testing total price calculation")
    cart.add_items("Apple")
    cart.add_items("Orange")

    item_database = ItemDatabase()
    item_database.get = Mock(side_effect = mock_get_item)
    assert cart.get_total_price(item_database) == 3.5

    