
# Updated test

from utils.driver_setup import get_driver
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
import config

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_login_addcart_logout():

    driver = get_driver()

    try:
        # Step 1 — Login
        login = LoginPage(driver)
        login.load(config.BASE_URL)
        login.login(config.USERNAME, config.PASSWORD)

       
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "inventory_container"))
        )

        # Step 2 — Add Product
        products = ProductsPage(driver)
        products.add_product_to_cart()

        # Step 3 — Open Cart
        products.open_cart()

        
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "cart_list"))
        )

        cart = CartPage(driver)
        cart.verify_product_present()

        # Step 4 — Click Continue Shopping
        continue_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "continue-shopping"))
        )
        continue_btn.click()

        
        WebDriverWait(driver, 10).until(
            EC.visibility_of_all_elements_located((By.CLASS_NAME, "inventory_item"))
        )

        # Step 5 — Logout
        products.logout()

        print("End-to-End Automation Completed Successfully")

    finally:
        driver.quit()
        