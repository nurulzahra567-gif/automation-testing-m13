import os
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

load_dotenv()

def test_login_staging():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)
    try:
        base_url = os.getenv("BASE_URL", "https://www.saucedemo.com")
        user = os.getenv("TEST_USER", "standard_user")
        passwd = os.getenv("TEST_PASS", "secret_sauce")

        driver.get(base_url)
        driver.find_element(By.ID, "user-name").send_keys(user)
        driver.find_element(By.ID, "password").send_keys(passwd)
        driver.find_element(By.ID, "login-button").click()

        assert "inventory.html" in driver.current_url
    finally:
        driver.quit()