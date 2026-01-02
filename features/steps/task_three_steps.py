from behave import when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


@when("I get Diceret column row 3")
def get_diceret_row3(context):
    time.sleep(1)
    content = context.driver.find_element(By.ID, "content")
    table = content.find_element(By.TAG_NAME, "table")
    rows = table.find_elements(By.TAG_NAME, "tr")
    
    header_row = rows[0]
    headers = header_row.find_elements(By.TAG_NAME, "th")
    column_index = 0
    for header in headers:
        if header.text == "Diceret":
            break
        column_index += 1
    
    data_row = rows[3]
    cells = data_row.find_elements(By.TAG_NAME, "td")
    context.value = cells[column_index].text
    time.sleep(1)


@then('value is "{expected}"')
def verify_value(context, expected):
    assert context.value == expected


@when("I count table cells")
def count_cells(context):
    time.sleep(1)
    content = context.driver.find_element(By.ID, "content")
    table = content.find_element(By.TAG_NAME, "table")
    rows = table.find_elements(By.TAG_NAME, "tr")
    
    data_rows = len(rows) - 1
    columns = len(rows[1].find_elements(By.TAG_NAME, "td"))
    context.cell_count = data_rows * columns
    time.sleep(1)


@then('there are {count:d} cells')
def verify_cell_count(context, count):
    assert context.cell_count == count


@when('I get Amet column values')
def get_amet_values(context):
    time.sleep(1)
    content = context.driver.find_element(By.ID, "content")
    table = content.find_element(By.TAG_NAME, "table")
    rows = table.find_elements(By.TAG_NAME, "tr")
    
    header_row = rows[0]
    headers = header_row.find_elements(By.TAG_NAME, "th")
    column_index = 0
    for header in headers:
        if header.text == "Amet":
            break
        column_index += 1
    
    values = []
    for row_num in range(1, len(rows)):
        data_row = rows[row_num]
        cells = data_row.find_elements(By.TAG_NAME, "td")
        values.append(cells[column_index].text)
    
    context.column_values = values
    time.sleep(1)


@then('value {value} should be in Amet column')
def verify_value_in_column(context, value):
    assert value in context.column_values, f"Expected {value} to be in Amet column but got {context.column_values}"


@when('I find coordinates of "{value1}" and "{value2}"')
def find_coordinates(context, value1, value2):
    time.sleep(1)
    content = context.driver.find_element(By.ID, "content")
    table = content.find_element(By.TAG_NAME, "table")
    rows = table.find_elements(By.TAG_NAME, "tr")
    
    coords1 = None
    coords2 = None
    
    for row_idx in range(1, len(rows)):
        row = rows[row_idx]
        cells = row.find_elements(By.TAG_NAME, "td")
        for col_idx in range(len(cells)):
            cell = cells[col_idx]
            if cell.text == value1:
                coords1 = (col_idx + 1, row_idx)
            if cell.text == value2:
                coords2 = (col_idx + 1, row_idx)
    
    context.coords1 = coords1
    context.coords2 = coords2
    time.sleep(1)


@then('"{value}" is at Column {col:d} and Row {row:d}')
def verify_coords(context, value, col, row):
    if value == "Definiebas7":
        assert context.coords1 == (col, row)
    elif value == "Iuvaret7":
        assert context.coords2 == (col, row)


@when("I capture button values")
def capture_values(context):
    time.sleep(1)
    content = context.driver.find_element(By.ID, "content")
    buttons = content.find_elements(By.CLASS_NAME, "button")
    context.initial_values = [button.text for button in buttons]
    time.sleep(1)


@when("I click green button")
def click_green(context):
    time.sleep(1)
    content = context.driver.find_element(By.ID, "content")
    buttons = content.find_elements(By.CLASS_NAME, "button")
    for button in buttons:
        if "alert" in button.get_attribute("class"):
            button.click()
            break
    time.sleep(3)


@then("button values changed")
def verify_changed(context):
    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.ID, "content"))
    )
    content = context.driver.find_element(By.ID, "content")
    updated = content.find_elements(By.CLASS_NAME, "button")
    updated_values = [button.text for button in updated]
    time.sleep(1)
    assert context.initial_values != updated_values, f"Button values did not change. Initial: {context.initial_values}, Updated: {updated_values}"

