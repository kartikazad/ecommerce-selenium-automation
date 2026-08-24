from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_submit_form():

    driver = webdriver.Chrome()

    try:
        driver.get("https://www.selenium.dev/selenium/web/web-form.html")

        wait = WebDriverWait(driver, 10)

        # Find text box
        text_box = wait.until(
            EC.presence_of_element_located((By.NAME, "my-text"))
        )

        text_box.send_keys("Kartik")

        # Find and click submit button
        submit_button = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button"))
        )

        submit_button.click()

        # Wait for result
        message = wait.until(
            EC.visibility_of_element_located((By.ID, "message"))
        )

        assert message.text == "Received!"

    finally:
        driver.quit()