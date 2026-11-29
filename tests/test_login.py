import os
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

load_dotenv()

def test_login_staging():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    try:
        base_url = (os.getenv("BASE_URL") or "https://www.saucedemo.com").strip()
        if not base_url.startswith("http"):
            base_url = "https://" + base_url

        user = (os.getenv("TEST_USER") or "standard_user").strip()
        passwd = (os.getenv("TEST_PASS") or "secret_sauce").strip()

        driver.get(base_url)
        driver.find_element(By.ID, "user-name").send_keys(user)
        driver.find_element(By.ID, "password").send_keys(passwd)
        driver.find_element(By.ID, "login-button").click()

        assert "inventory.html" in driver.current_url
    finally:
        driver.quit()