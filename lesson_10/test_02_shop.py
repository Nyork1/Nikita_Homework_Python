import allure
from selenium import webdriver
from lesson_10.login_page import LoginPage
from lesson_10.shop_page import ShopPage
from lesson_10.cart_page import CartPage
from lesson_10.checkout_page import CheckoutPage


@allure.title("Проверка оформления заказа в интернет-магазине")
@allure.description(
    "Авторизация, добавление 3 товаров в корзину и проверка итоговой суммы."
)
@allure.feature("Интернет-магазин")
@allure.severity(allure.severity_level.CRITICAL)
def test_shop_checkout():
    driver = webdriver.Firefox()

    with allure.step("Открыть магазин и авторизоваться"):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

    with allure.step("Добавить три товара в корзину и перейти в неё"):
        shop_page = ShopPage(driver)
        shop_page.add_item_to_cart("add-to-cart-sauce-labs-backpack")
        shop_page.add_item_to_cart("add-to-cart-sauce-labs-bolt-t-shirt")
        shop_page.add_item_to_cart("add-to-cart-sauce-labs-onesie")
        shop_page.go_to_cart()

    with allure.step("Проверить количество товаров и нажать Checkout"):
        cart_page = CartPage(driver)
        assert cart_page.get_cart_items_count() == 3
        cart_page.click_checkout()

    with allure.step("Заполнить форму доставки и проверить итоговую сумму"):
        checkout_page = CheckoutPage(driver)
        checkout_page.fill_form("Иван", "Петров", "123456")
        total_text = checkout_page.get_total_price()
        driver.quit()
        assert total_text == "Total: $58.29"
