from selenium import webdriver
from selenium.webdriver.common.by import By


def test_form_submission():
    driver = webdriver.Chrome()
    driver.get("https://httpbin." + "qa-territory.online/forms/post")

    name_input = driver.find_element(By.NAME, "custname")
    name_input.send_keys("Иван Иванов")

    submit_btn = driver.find_element(By.TAG_NAME, "button")
    submit_btn.click()

    assert "/post" in driver.current_url

    driver.quit()
