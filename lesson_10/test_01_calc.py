import allure
from selenium import webdriver
from lesson_10.calculator_page import CalculatorPage


@allure.title("Проверка сложения в медленном калькуляторе")
@allure.description(
    "Устанавливает задержку 45 секунд, складывает 7 и 8 и проверяет результат."
)
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.NORMAL)
def test_slow_calculator():
    driver = webdriver.Chrome()
    calc_page = CalculatorPage(driver)

    with allure.step("Открыть страницу калькулятора"):
        calc_page.open()

    with allure.step("Установить задержку вычислений 45 секунд"):
        calc_page.set_delay(45)

    with allure.step("Нажать кнопки 7, +, 8, ="):
        calc_page.click_button("7")
        calc_page.click_button("+")
        calc_page.click_button("8")
        calc_page.click_button("=")

    with allure.step("Дождаться результата и проверить, что он равен 15"):
        result = calc_page.get_result("15")
        driver.quit()
        assert result == "15"
