from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException, TimeoutException
from datetime import datetime
import sys
import time

original_print = print
def print(*args, **kwargs):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    original_print(f"{timestamp} -", *args, **kwargs)

print("Setting up headless Selenium WebDriver...")

chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--window-size=1920,1080")

service = Service(executable_path="/usr/bin/chromedriver")

# Initialize WebDriver
driver = webdriver.Chrome(service=service, options=chrome_options)
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://www.saucedemo.com/")
    
    username = "standard_user"
    password = "secret_sauce"
    print(f"Attempting login with user '{username}'")
    
    wait.until(EC.presence_of_element_located((By.ID, "user-name"))).send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()
    
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "inventory_list")))
    print("Login successful!")

    # Add all products to the cart
    print("Adding all products to the cart...")
    products = driver.find_elements(By.CLASS_NAME, "inventory_item")
    added_products = []

    for product in products:
        try:
            name = product.find_element(By.CLASS_NAME, "inventory_item_name").text
            button = product.find_element(By.TAG_NAME, "button")
            button.click()
            added_products.append(name)
            print(f"Added '{name}' to cart")
        except (NoSuchElementException, StaleElementReferenceException) as e:
            print(f"Failed to add a product: {e}")

    print("Products added:", added_products)

    # Navigate to cart
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "cart_list")))

    # Remove all products safely
    print("Removing all products from the cart...")
    while True:
        cart_items = driver.find_elements(By.CLASS_NAME, "cart_item")
        if not cart_items:
            break
        for item in cart_items:
            try:
                name = item.find_element(By.CLASS_NAME, "inventory_item_name").text
                button = item.find_element(By.TAG_NAME, "button")
                button.click()
                print(f"Removed '{name}' from cart")
                time.sleep(0.5)
            except (NoSuchElementException, StaleElementReferenceException):
                continue

    print("All products removed. Test suite completed successfully!")

except TimeoutException as e:
    print("Test suite failed due to timeout:", e)

except Exception as e:
    print("Test suite failed with exception:", e)

finally:
    driver.quit()
    print("Selenium WebDriver closed.")