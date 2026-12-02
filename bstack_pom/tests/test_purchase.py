import pytest


@pytest.mark.smoke
def test_complete_purchase(logged_in_home, shipping_details):
    logged_in_home.add_product_to_cart(0)
    confirmation = logged_in_home.cart.checkout().fill_shipping(**shipping_details).submit()
    assert "successfully placed" in confirmation.message().lower()


@pytest.mark.demo_fail
def test_deliberate_fail_for_screenshot(logged_in_home):

    assert logged_in_home.logged_in_user() == "wronguser"
