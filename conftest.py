import os
import time

import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from pages.login_page import LoginPage
from screenshot_utility import take_screenshot
from pages.inventory_page import InventoryPage

load_dotenv()

@pytest.fixture(scope="session") # decorator
def driver():
    # Create a ChromeOptions object to customize the behaviour of Chrome
    options=webdriver.ChromeOptions()

    # Skip Chrome’s first‑run setup dialogs (welcome, default browser, etc.)
    options.add_argument("--no-first-run")

    # Disable Chrome features related to password checks/onboarding
    options.add_argument("--disable-features=PasswordManagerOnboarding,PasswordCheck")

    # Set Chrome preferences to completely turn off the password manager UI
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    })

    #Initializing Chrome browser with chrome options
    # options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    service = Service("C:\\Users\\ketan\\Downloads\\WebDrivers\\chromedriver-win64\\chromedriver.exe")
    driver=webdriver.Chrome(options=options,service=service)
    driver.maximize_window()

    # Yield use step by step:
    # 1. Pytest calls the fixture yield driver
    # 2. Browser opens
    # 3. yield driver sends the driver to the test
    # 4. Test runs
    # 5. Test finishes
    # 6. Code after yield runs
    # 7. Browser closes (driver.quit())
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def logged_in_user(driver):
    loginPage = LoginPage(driver)
    loginPage.load(os.getenv("BASE_URL"))
    loginPage.login(os.getenv("USER"),os.getenv("PASSWORD"))
    return driver

@pytest.fixture
def base_url():
    return {
        "base_url":os.getenv("BASE_URL")
            }

@pytest.fixture
def credentials():
    return {
        "username":os.getenv("USER"),
        "password":os.getenv("PASSWORD")
        }

@pytest.fixture
def information():
    return {
        "fname":os.getenv("FNAME"),
        "lname":os.getenv("LNAME"),
        "code":os.getenv("CODE")
        }

@pytest.fixture(scope="function")
def item_in_cart(logged_in_user):
    inventoryPage = InventoryPage(logged_in_user)
    inventoryPage.itemSeletion()
    inventoryPage.itemCheck()
    return logged_in_user

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver=item.funcargs.get("driver")
        if driver:
            take_screenshot(driver,f"FAILED_{item.name}")