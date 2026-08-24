from selenium import webdriver
from selenium.webdriver.common.by import By


def test_submit_form():

    driver = webdriver.Chrome()

    driver.get("https://www.selenium.dev/selenium/web/web-form.html")

    text_box = driver.find_element(By.NAME, "my-text")

    text_box.send_keys("Kartik")

    submit_button = driver.find_element(By.CSS_SELECTOR, "button")

    submit_button.click()

    message = driver.find_element(By.ID, "message")

    assert message.text == "Received!"

    driver.quit()