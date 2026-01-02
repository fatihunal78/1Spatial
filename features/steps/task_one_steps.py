from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


@given('I open "{url}"')
def open_url(context, url):
    context.driver.get(url)
    time.sleep(2)


@when("I click Start")
def click_start(context):
    start_container = context.driver.find_element(By.ID, "start")
    start_button = start_container.find_element(By.TAG_NAME, "button")
    start_button.click()
    time.sleep(1)


@then('I see "{text}"')
def verify_text(context, text):
    loading = context.driver.find_element(By.ID, "loading")
    WebDriverWait(context.driver, 10).until(
        EC.invisibility_of_element(loading)
    )
    finish_text = context.driver.find_element(By.ID, "finish")
    time.sleep(1)
    assert finish_text.text == text

