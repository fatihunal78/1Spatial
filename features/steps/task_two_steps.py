from behave import when, then
from selenium.webdriver.common.by import By
import time


@when('I count nested divs under Siblings with class containing parent')
def count_divs_with_parent_class(context):
    siblings_header = context.driver.find_element(By.ID, "siblings")
    time.sleep(1)
    nested_divs_with_parent = siblings_header.find_elements(By.XPATH, ".//div[contains(@class, 'parent')]")
    context.div_count = len(nested_divs_with_parent)
    time.sleep(1)


@then('there are {count:d} nested divs')
def verify_div_count(context, count):
    assert context.div_count == count, f"Expected {count} nested divs but found {context.div_count}"

