# Nikita_Homework_Python

## Запуск автотестов с формированием отчёта Allure

1. Установите зависимости из файла `requirements.txt`:
   '''bash
   pip install -r requirements.txt
   ```

2. Запустите тесты из папки `lesson_10` с сохранением результатов для Allure:
   ```bash
   pytest lesson_10 --alluredir=allure-results
   ```

3. Сформируйте и откройте отчёт в браузере:
   ```bash
   allure serve allure-results
   ```