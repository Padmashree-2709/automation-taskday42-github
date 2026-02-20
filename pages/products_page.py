from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProductsPage:

    def __init__(self, driver):
        self.driver = driver

    add_to_cart_btn = (By.ID, "add-to-cart-sauce-labs-backpack")
    cart_icon = (By.CLASS_NAME, "shopping_cart_link")
    logout_menu = (By.ID, "react-burger-menu-btn")
    logout_link = (By.ID, "logout_sidebar_link")

    def add_product_to_cart(self):
        self.driver.find_element(*self.add_to_cart_btn).click()

    def open_cart(self):
        self.driver.find_element(*self.cart_icon).click()

    def logout(self):
        # Click menu button
        self.driver.find_element(*self.logout_menu).click()

        # Wait until logout becomes clickable
        wait = WebDriverWait(self.driver, 10)
        logout_btn = wait.until(
            EC.element_to_be_clickable(self.logout_link)
        )

        # Click logout
        logout_btn.click()