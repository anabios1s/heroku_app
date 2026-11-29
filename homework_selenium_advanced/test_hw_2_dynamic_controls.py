from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_dynamic_controls(driver):
    driver.get("https://the-internet.herokuapp.com/dynamic_controls")

    wait = WebDriverWait(driver, 10)

    remove_button = driver.find_element(By.CSS_SELECTOR, "#checkbox-example button")
    remove_button.click()
    wait.until(EC.text_to_be_present_in_element((By.ID, "message"), "It's gone!"))
    assert len(driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")) == 0

    input_field = driver.find_element(By.CSS_SELECTOR, "#input-example input")
    assert not input_field.is_enabled()

    enable_button = driver.find_element(By.CSS_SELECTOR, "#input-example button")
    enable_button.click()
    wait.until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, "#input-example #message"),"It's enabled!"))
    assert input_field.is_enabled()
