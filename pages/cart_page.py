from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    def __init__(self, driver):
        self.driver = driver

    def open(self):

        cart_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//div[contains(normalize-space(), 'Cart:')]")
            )
        )

        cart_button.click()

    def get_cart_text(self):

        cart = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//div[contains(normalize-space(), 'Cart:')]")
            )
        )

        return cart.text

    def get_product_name(self):

        product_name = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//h2[contains(normalize-space(), 'Blue T-Shirt')]")
            )
        )

        return product_name.text