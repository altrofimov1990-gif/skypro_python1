import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestDataTypesForm:
    @pytest.fixture(autouse=True)
    def setup(self):
        # Инициализация драйвера Edge 
        self.driver = webdriver.Edge()
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 20)
        yield
        # Закрытие браузера после теста
        self.driver.quit()

    def test_form_validation(self):
        # Открытие страницы
        self.driver.get("https://bonigarcia.dev/selenium-webdriver-java/data-types.html")

        # Заполнение формы
        self.wait.until(EC.presence_of_element_located((By.NAME, "first-name"))).send_keys("Иван")
        self.wait.until(EC.presence_of_element_located((By.NAME, "last-name"))).send_keys("Петров")
        self.wait.until(EC.presence_of_element_located((By.NAME, "address"))).send_keys("Ленина, 55-3")
        self.wait.until(EC.presence_of_element_located((By.NAME, "email"))).send_keys("test@skypro.com")
        self.wait.until(EC.presence_of_element_located((By.NAME, "phone"))).send_keys("+7985899998787")
        # Zip code оставляем пустым
        self.wait.until(EC.presence_of_element_located((By.NAME, "zip-code"))).clear()
        self.wait.until(EC.presence_of_element_located((By.NAME, "city"))).send_keys("Москва")
        self.wait.until(EC.presence_of_element_located((By.NAME, "country"))).send_keys("Россия")
        self.wait.until(EC.presence_of_element_located((By.NAME, "job-position"))).send_keys("QA")
        self.wait.until(EC.presence_of_element_located((By.NAME, "company"))).send_keys("SkyPro")

        # Нажатие кнопки Submit
        submit_button = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))
        )
        submit_button.click()

        # Проверка валидации полей
        # Zip code должен быть подсвечен красным (класс 'alert-danger')
        zip_code_field = self.driver.find_element(By.NAME, "zip-code")
        assert "alert-danger" in zip_code_field.get_attribute("class"), "Поле Zip code не подсвечено красным"

        # Остальные поля должны быть подсвечены зелёным (класс 'alert-success')
        other_fields = [
            self.driver.find_element(By.NAME, "first-name"),
            self.driver.find_element(By.NAME, "last-name"),
            self.driver.find_element(By.NAME, "address"),
            self.driver.find_element(By.NAME, "email"),
            self.driver.find_element(By.NAME, "phone"),
            self.driver.find_element(By.NAME, "city"),
            self.driver.find_element(By.NAME, "country"),
            self.driver.find_element(By.NAME, "job-position"),
            self.driver.find_element(By.NAME, "company")
        ]

        for field in other_fields:
            assert "alert-success" in field.get_attribute("class"), f"Поле {field.get_attribute('name')} не подсвечено зелёным"