from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import logging


def before_scenario(context, scenario):
    options = Options()
    options.add_argument("--no-sandbox")  # Disable Chrome sandbox for compatibility
    options.add_argument("--disable-dev-shm-usage")  # Overcome limited resource problems
    options.add_experimental_option('excludeSwitches', ['enable-logging'])  # Disable Chrome logging
    options.add_argument("--log-level=3")  # Suppress Chrome log output
    context.driver = webdriver.Chrome(options=options)  # Initialize Chrome WebDriver
    context.driver.implicitly_wait(10)  # Set global wait time for element finding
    logging.getLogger('selenium').setLevel(logging.WARNING)  # Reduce Selenium log verbosity


def after_scenario(context, scenario):
    if hasattr(context, 'driver'):
        context.driver.quit()


