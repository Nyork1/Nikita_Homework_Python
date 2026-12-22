from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_dynamic_loading():
    driver = webdriver.Chrome()
    url = "https://the-internet.herokuapp.com/dynamic_loading/2"
    driver.get(url)

    start_button = driver.find_element(By.CSS_SELECTOR, "#start button")
    start_button.click()

    wait = WebDriverWait(driver, 15)
    finish_text = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "#finish h4"))
    )

    driver.save_screenshot("lesson_06/hello_world.png")
    assert finish_text.text == "Hello World!"

    driver.quit()
