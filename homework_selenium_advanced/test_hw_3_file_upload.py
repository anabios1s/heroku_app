from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

def test_file_upload(driver, tmp_path):
    driver.get("https://the-internet.herokuapp.com/upload")

    file_path = tmp_path / "test_file.txt"
    file_path.write_text("Test file for upload", encoding="utf-8")
    upload_input = driver.find_element(By.ID, "file-upload")
    upload_input.send_keys(str(file_path.resolve()))
    driver.find_element(By.ID, "file-submit").click()
    uploaded_file = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "uploaded-files")))
    assert uploaded_file.text.strip() == file_path.name
