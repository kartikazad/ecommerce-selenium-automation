from pages.home_page import HomePage


def test_homepage_loads(driver):

    home_page = HomePage(driver)

    home_page.open()

    assert home_page.get_page_title() == "Mini Store"


def test_cart_starts_empty(driver):

    home_page = HomePage(driver)

    home_page.open()

    assert "Cart: 0" in home_page.get_cart_text()


def test_add_product_to_cart(driver):

    home_page = HomePage(driver)

    home_page.open()

    home_page.click_add_to_cart()

    assert "Cart: 1" in home_page.get_cart_text()

    assert home_page.is_product_added()

def test_add_two_products(driver):

    home_page = HomePage(driver)

    home_page.open()

    home_page.add_product("Blue T-Shirt")
    home_page.add_product("Red Sneakers")

    assert "Cart: 2" in home_page.get_cart_text()
def test_product_is_marked_as_added(driver):

    home_page = HomePage(driver)

    home_page.open()

    home_page.click_add_to_cart()

    assert home_page.is_product_added()


def test_add_specific_product(driver):

    home_page = HomePage(driver)

    home_page.open()

    home_page.add_product("Blue T-Shirt")

    assert home_page.is_product_added_by_name("Blue T-Shirt")
def test_add_multiple_specific_products(driver):

    home_page = HomePage(driver)

    home_page.open()

    home_page.add_product("Blue T-Shirt")
    home_page.add_product("Red Sneakers")

    assert home_page.is_product_added_by_name("Blue T-Shirt")
    assert home_page.is_product_added_by_name("Red Sneakers")
    assert "Cart: 2" in home_page.get_cart_text()