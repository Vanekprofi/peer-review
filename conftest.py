import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def pytest_addoption(parser):
    """Регистрируем параметр --language для передачи из командной строки."""
    parser.addoption(
        "--language",
        default="en",
        help="Язык интерфейса браузера (например: en, ru, fr, es)"
    )


@pytest.fixture(scope="function")
def browser(request):
    """Фикстура, запускающая Chrome с нужным языком."""
    language = request.config.getoption("--language")
    options = Options()
    # Передаём язык через аргумент Chrome — сайт определит его по заголовку
    options.add_argument(f"--lang={language}")
    # Отключаем уведомления, чтобы не мешали проверке
    options.add_argument("--disable-notifications")
    
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()