from selenium.webdriver import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_context_menu(driver):
    driver.get("https://the-internet.herokuapp.com/context_menu")

    boxek = driver.find_element(By.ID, "hot-spot")
    ActionChains(driver).context_click(boxek).perform()
    alert = WebDriverWait(driver, 10).until(EC.alert_is_present())
    assert alert.text == "You selected a context menu"
    alert.accept()
