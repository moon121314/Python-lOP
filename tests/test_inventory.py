import pytest

from src.inventory import calculate_restock


def test_insufficient_stock():
    assert calculate_restock(500, 350) == 150


def test_excess_stock():
    assert calculate_restock(300, 500) == 0


def test_equal_stock():
    assert calculate_restock(200, 200) == 0


def test_negative_stock():
    with pytest.raises(ValueError):
        calculate_restock(500, -100)