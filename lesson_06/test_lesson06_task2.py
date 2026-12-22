from selenium import webdriver


def test_session_storage_auth():
    driver = webdriver.Chrome()
    driver.get("https://gitflic.ru")

    # 1. Авторизация под первым пользователем (nyork79)
    driver.add_cookie({"name": "SESSION", "value": "MjFkZTcwZDQtMWU0OC00YzgwLWFhNzAtYjdiYjIzY2EyYjA3"})  # noqa: E501
    driver.refresh()
    driver.get("https://gitflic.ru/user/nyork79")
    url_user_1 = driver.current_url

    # 2. Разлогин и авторизация под вторым пользователем
    driver.delete_all_cookies()
    driver.add_cookie({"name": "SESSION", "value": "ZDM4MzQ4ODktMzJlMi00MjgzLWEyMGMtYzZhZmU3ZDU3NjEy"})  # noqa: E501
    driver.refresh()
    driver.get("https://gitflic.ru/user/reni1231")
    url_user_2 = driver.current_url

    assert url_user_1 != url_user_2

    driver.quit()
