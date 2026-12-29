from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    def __init__(self, driver: WebDriver) -> None:
        """Создает страницу корзины."""
        self.driver = driver

    def get_cart_items_count(self) -> int:
        """Возвращает количество товаров в корзине."""
        items = self.driver.find_elements(By.CLASS_NAME, "cart_item")
        return len(items)

    def click_checkout(self) -> None:
        """Нажимает кнопку оформления заказа."""
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()
