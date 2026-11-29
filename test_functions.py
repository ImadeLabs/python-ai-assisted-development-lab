"""Pytest tests for functions.py."""
import pytest

from functions import calculate_discount, normalize_name, summarize_sales, word_count


def test_normalize_name_trims_and_collapses_spaces():
    assert normalize_name("  Ada   Lovelace  ") == "Ada Lovelace"


def test_calculate_discount():
    assert calculate_discount(100, 15) == 85.00


@pytest.mark.parametrize("price,discount", [(-1, 10), (100, -1), (100, 101)])
def test_discount_rejects_invalid_values(price, discount):
    with pytest.raises(ValueError):
        calculate_discount(price, discount)


def test_summarize_sales():
    assert summarize_sales([10, 20, 30]) == {
        "count": 3, "total": 60, "average": 20, "maximum": 30
    }


def test_summarize_empty_sales():
    assert summarize_sales([]) == {
        "count": 0, "total": 0, "average": 0.0, "maximum": 0.0
    }


def test_summarize_sales_rejects_negative_values():
    with pytest.raises(ValueError):
        summarize_sales([10, -2])


def test_word_count():
    assert word_count("Python with AI assistance") == 4


def test_word_count_empty_text():
    assert word_count("") == 0
