from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    def __init__(self, driver: WebDriver) -> None:
        """Создает страницу калькулятора."""
        self.driver = driver
        self.url = ("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")  # noqa: E501

    def open(self) -> None:
        """Открывает страницу калькулятора в браузере."""
        self.driver.get(self.url)

    def set_delay(self, seconds: int) -> None:
        """Ставит время задержки вычислений."""
        delay_input = self.driver.find_element(By.CSS_SELECTOR, "#delay")
        delay_input.clear()
        delay_input.send_keys(str(seconds))

    def click_button(self, text: str) -> None:
        """Нажимает на кнопку калькулятора с указанным символом."""
        self.driver.find_element(By.XPATH, f"//span[text()='{text}']").click()

    def get_result(self, expected_text: str, timeout: int = 50) -> str:
        """Ожидает появления результата на экране и возвращает его."""
        wait = WebDriverWait(self.driver, timeout)
        wait.until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, ".screen"), expected_text
            )
        )
        return self.driver.find_element(By.CSS_SELECTOR, ".screen").text
