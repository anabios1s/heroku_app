from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

def test_iframe(driver):
    driver.get("https://the-internet.herokuapp.com/iframe")

    iframe = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "mce_0_ifr")))
    driver.switch_to.frame(iframe)
    content = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "tinymce")))
    assert content.text.strip() == "Your content goes here."

    driver.switch_to.default_content()
