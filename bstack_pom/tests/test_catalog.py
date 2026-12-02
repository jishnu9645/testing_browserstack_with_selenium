import pytest

from pages.home_page import HomePage


@pytest.mark.smoke
def test_products_are_listed(driver):
    home = HomePage(driver).open()
    assert home.product_count() > 0


def test_add_product_to_cart(logged_in_home):
    logged_in_home.add_product_to_cart(0)
    assert logged_in_home.cart.item_count() == 1
