from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:

    URL = "https://mini-ecommerce-store-nine.vercel.app/"

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    def get_page_title(self):
        return self.driver.title

    def get_cart_text(self):
        return self.driver.find_element(
            By.XPATH, "//*[contains(text(), 'Cart:')]"
        ).text

    def click_add_to_cart(self):

        add_to_cart_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//button[contains(normalize-space(), 'Add to Cart')]"
                )
            )
        )

        add_to_cart_button.click()

    def is_product_added(self):

        added_button = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//button[contains(normalize-space(), 'Added')]"
                )
            )
        )

        return not added_button.is_enabled()

    def add_product(self, product_name):

        product_card = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    f"//h2[normalize-space()='{product_name}']"
                    "/ancestor::div[.//button[contains(normalize-space(), "
                    "'Add to Cart') or contains(normalize-space(), "
                    "'Added')]][1]"
                )
            )
        )

        add_button = product_card.find_element(
            By.XPATH,
            ".//button[contains(normalize-space(), 'Add to Cart')]"
        )

        add_button.click()

    def is_product_added_by_name(self, product_name):

        product_card = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    f"//h2[normalize-space()='{product_name}']"
                    "/ancestor::div[.//button[contains(normalize-space(), "
                    "'Add to Cart') or contains(normalize-space(), "
                    "'Added')]][1]"
                )
            )
        )

        added_button = product_card.find_element(
            By.XPATH,
            ".//button[contains(normalize-space(), 'Added')]"
        )

        return not added_button.is_enabled()