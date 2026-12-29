from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ShopPage:
    def __init__(self, driver: WebDriver) -> None:
        """Создает главную страницу каталога товаров."""
        self.driver = driver

    def add_item_to_cart(self, item_id: str) -> None:
        """Добавляет товар в корзину по идентификатору кнопки."""
        wait = WebDriverWait(self.driver, 10)
        wait.until(
            EC.visibility_of_element_located((By.ID, item_id))
        ).click()

    def go_to_cart(self) -> None:
        """Переходит на страницу корзины."""
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
