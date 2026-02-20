from selenium.webdriver.common.by import By


class CartPage:

    def __init__(self, driver):
        self.driver = driver

    cart_item = (By.CLASS_NAME, "inventory_item_name")

    def verify_product_present(self):
        item = self.driver.find_element(*self.cart_item).text
        assert "Sauce Labs Backpack" in item