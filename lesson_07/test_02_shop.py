from selenium import webdriver
from lesson_07.login_page import LoginPage
from lesson_07.shop_page import ShopPage
from lesson_07.cart_page import CartPage
from lesson_07.checkout_page import CheckoutPage


def test_shop_checkout():
    driver = webdriver.Firefox()

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    shop_page = ShopPage(driver)
    shop_page.add_item_to_cart("add-to-cart-sauce-labs-backpack")
    shop_page.add_item_to_cart("add-to-cart-sauce-labs-bolt-t-shirt")
    shop_page.add_item_to_cart("add-to-cart-sauce-labs-onesie")
    shop_page.go_to_cart()

    cart_page = CartPage(driver)
    assert cart_page.get_cart_items_count() == 3
    cart_page.click_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_form("Иван", "Петров", "123456")
    total_text = checkout_page.get_total_price()

    driver.quit()

    assert total_text == "Total: $58.29"
