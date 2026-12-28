import time
from selenium.webdriver.common.by import By


def test_add_to_basket_button_is_present(browser):
    """Проверяет, что на странице товара есть кнопка добавления в корзину."""
    browser.get("http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/")
    
    # Пауза для визуальной проверки рецензентом (можно убрать после проверки)
    time.sleep(30)
    
    # Уникальный селектор кнопки добавления в корзину
    button = browser.find_element(By.CSS_SELECTOR, "button.btn-add-to-basket")
    
    assert button.is_displayed(), "Кнопка 'Add to basket' не отображается на странице"
    assert button.text != "", "Текст на кнопке пустой"